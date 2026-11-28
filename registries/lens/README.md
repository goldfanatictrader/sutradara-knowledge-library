# Lens Registry v0.1

965 source lens profile elements in 16 original Lensfun XML files. The source files are vendored, not just links. They include mounts, model names and, where present, calibration observations of distortion, lateral chromatic aberration and vignetting. Individual profiles can differ by crop factor or mount; counts are not unique hardware counts. These are third-party calibration profiles, not manufacturer specifications or evidence of subjective lens aesthetics.

## Build the searchable index

```bash
python registries/lens/build_index.py
```

Produces JSON and SQLite/FTS5 locally. The script validates each source Git blob SHA and profile count. Generated output has not been executed or published in this commit. Data and normalized derivatives are CC BY-SA 3.0; see [upstream attribution and license](upstream/lensfun/README.md).

## Coverage gaps

Cine lenses (ARRI/Zeiss, Cooke, Panavision, Angénieux, Leica/Leitz, Atlas, Hawk, Kowa and others), detailed optical prescriptions, T-stops, breathing measurements, focus falloff, flare/bokeh character and authentic model-specific photographs remain incomplete or unavailable. Do not infer these properties from a Lensfun profile. Visual diagrams and photographic reference sources are documented separately.

## Visual companion

[18 optical concept diagrams](GALLERY.md) · [Machine-readable concepts](optical_characteristics.json) · [Photographic source index](authentic_sources.json). Diagrams are original explanatory SVGs, not authentic lens output. No photographic assets have been vendored yet.
