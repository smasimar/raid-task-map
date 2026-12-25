// Sharper text in the window. The ui library puts each letter at a quarter of a pixel and draws it in
// gray, so the vertical lines of small text become two pale pixels wide. This file makes DirectWrite
// use whole pixels for small text: the letter widths and shapes that Windows made for the screen.
//
// The library has no setting for it. It calls DWriteCreateFactory, and the linker takes the one here.
// It calls the real one and changes two functions of the objects, only in this program.
#include <windows.h>
#include <stdint.h>

#define SMALL_PX 20.0f  // larger text has enough pixels

typedef HRESULT(WINAPI *Create)(int kind, const IID *iid, void **factory);
typedef HRESULT(WINAPI *CreateAnalyzer)(void *self, void **analyzer);
// IDWriteFactory3::CreateGlyphRunAnalysis
typedef HRESULT(WINAPI *Raster)(void *self, const void *run, const void *transform, int rendering, int measuring,
                                int grid_fit, int antialias, float x, float y, void **analysis);
// IDWriteTextAnalyzer::GetGlyphPlacements and GetGdiCompatibleGlyphPlacements
typedef HRESULT(WINAPI *Place)(void *self, const WCHAR *text, const UINT16 *clusters, void *text_props, UINT32 text_len,
                               const UINT16 *glyphs, const void *glyph_props, UINT32 count, void *face, float em,
                               BOOL sideways, BOOL rtl, const void *script, const WCHAR *locale, const void **features,
                               const UINT32 *feature_lens, UINT32 feature_ranges, float *advances, void *offsets);
typedef HRESULT(WINAPI *PlaceGdi)(void *self, const WCHAR *text, const UINT16 *clusters, void *text_props, UINT32 text_len,
                                  const UINT16 *glyphs, const void *glyph_props, UINT32 count, void *face, float em,
                                  float pixels_per_dip, const void *transform, BOOL natural, BOOL sideways, BOOL rtl,
                                  const void *script, const WCHAR *locale, const void **features,
                                  const UINT32 *feature_lens, UINT32 feature_ranges, float *advances, void *offsets);

typedef struct {
    void *face;
    float em;
} RunHead;  // the start of DWRITE_GLYPH_RUN

enum { CREATE_ANALYZER = 21, RASTER = 31, PLACE = 8, PLACE_GDI = 9 };

static Raster real_raster;
static Place real_place;

static HRESULT WINAPI raster(void *self, const void *run, const void *transform, int rendering, int measuring,
                             int grid_fit, int antialias, float x, float y, void **analysis) {
    if (((const RunHead *)run)->em <= SMALL_PX) {
        rendering = 2;  // GDI classic
        measuring = 1;
        x = x < 0.5f ? 0.0f : 1.0f;
    }
    return real_raster(self, run, transform, rendering, measuring, grid_fit, antialias, x, y, analysis);
}

static HRESULT WINAPI place(void *self, const WCHAR *text, const UINT16 *clusters, void *text_props, UINT32 text_len,
                            const UINT16 *glyphs, const void *glyph_props, UINT32 count, void *face, float em,
                            BOOL sideways, BOOL rtl, const void *script, const WCHAR *locale, const void **features,
                            const UINT32 *feature_lens, UINT32 feature_ranges, float *advances, void *offsets) {
    if (em <= SMALL_PX) {
        PlaceGdi gdi = (PlaceGdi)(*(void ***)self)[PLACE_GDI];
        HRESULT hr = gdi(self, text, clusters, text_props, text_len, glyphs, glyph_props, count, face, em, 1.0f, NULL,
                         FALSE, sideways, rtl, script, locale, features, feature_lens, feature_ranges, advances, offsets);
        if (SUCCEEDED(hr)) return hr;
    }
    return real_place(self, text, clusters, text_props, text_len, glyphs, glyph_props, count, face, em, sideways, rtl,
                      script, locale, features, feature_lens, feature_ranges, advances, offsets);
}

// Puts `ours` in the function table of a COM object and gives the function that was there.
static void *swap(void *object, int slot, void *ours) {
    void **at = &(*(void ***)object)[slot];
    void *was = *at;
    DWORD old;
    if (was == ours || !VirtualProtect(at, sizeof *at, PAGE_READWRITE, &old)) return NULL;
    *at = ours;
    VirtualProtect(at, sizeof *at, old, &old);
    return was;
}

HRESULT WINAPI DWriteCreateFactory(int kind, const IID *iid, void **factory) {
    HMODULE lib = LoadLibraryExW(L"dwrite.dll", NULL, LOAD_LIBRARY_SEARCH_SYSTEM32);
    Create real = lib ? (Create)(void *)GetProcAddress(lib, "DWriteCreateFactory") : NULL;
    if (!real) return E_FAIL;
    HRESULT hr = real(kind, iid, factory);
    if (FAILED(hr) || real_raster) return hr;
    void *analyzer = NULL;
    if (FAILED(((CreateAnalyzer)(*(void ***)*factory)[CREATE_ANALYZER])(*factory, &analyzer))) return hr;
    // both or none: the widths and the shapes belong together
    real_place = (Place)(*(void ***)analyzer)[PLACE];
    real_raster = (Raster)(*(void ***)*factory)[RASTER];
    if (swap(analyzer, PLACE, (void *)place) && !swap(*factory, RASTER, (void *)raster)) swap(analyzer, PLACE, (void *)real_place);
    ((IUnknown *)analyzer)->lpVtbl->Release((IUnknown *)analyzer);
    return hr;
}
