# Roadmap and coverage audit

Status vocabulary: **available** = bundled and usable; **partial** = some evidence exists but coverage or verification is incomplete; **indexed** = source links only; **planned** = not implemented. No target counts are arbitrary completion criteria.

| Workstream | Current status | Acceptance condition |
| --- | --- | --- |
| Canonical audiovisual terminology | Partial: 3,131 records | Reconcile all in-scope terms against selected source snapshots, review duplicates and homonyms, validate stable IDs and redirects |
| Video type and genre | Partial | Crosswalk applicable genre/form and broadcast taxonomies; reconcile overlaps and regional definitions |
| Visual style and art history | Partial: legacy 820 labels | Import scoped Getty and other documented vocabularies, separate medium/lighting/color/texture, verify definitions and references |
| Cinematography, composition, lighting, color, directing, acting, editing, VFX, audio, animation and production | Partial | Deepen technique records with sourced definitions, conditions, applications, limitations and relevant visual/motion/audio evidence |
| Architecture, culture, costume, material and environment | Partial | Define geographic/period scope, expand authentic references, document cultural context |
| Camera identity | Partial: 794 exact-match identities | Reconcile in-scope modern, discontinued, historic, cinema, photo, broadcast, action, phone, drone, 360, industrial, scientific and CCTV catalogs; audit variants and regional aliases |
| Camera specifications | Partial: 829 observations | Confirm model-specific sensor modes, codec and recording combinations, optics/mount, exposure, color, media, connectivity, physical and power fields where applicable; document firmware and unknowns |
| Camera visual character | Indexed only | Acquire permissible original samples; record capture and color pipeline; use controlled comparisons for device-level inferences |
| Lens hardware | Partial: 965 Lensfun profiles in 16 XML files, 18 optical concepts and diagrams | Brand/model/variant inventory, mount and optical specifications, documented focal length/aperture/coverage/distortion/bokeh/flare samples |
| Human pose | Partial: 94 selected poses and 94 WebP images; 406 indexed views | Complete multi-angle coverage, authentic photos, motion, and biomechanical review |
| Lighting techniques | Partial: 20 setups and 20 explanatory SVGs | Controlled photographs, measured lighting conditions and expert review |
| Film stock and filters | Planned as dedicated hardware registries | Inventory manufacturers, stocks/formats/processing and filter properties; source authentic scans or comparisons |
| Lighting equipment, rigs, audio hardware, drones and sensors | Planned as dedicated hardware registries | Source model inventory, specifications, compatible systems and limitations |
| Authentic still library | Indexed: 29 camera source records; zero local images | Download or acquire permitted JPG/RAW assets; verify decode, identity, provenance, checksum, rights and processing status |
| Motion and performance library | Indexed cinema sources only | Acquire permitted video assets for movement, blocking, acting, editing, VFX and animation; label timing and camera/subject behavior |
| Audio library | Planned | Acquire permitted WAV/MP3 clips for ambience, Foley, dialogue, sound design and music concepts; label rights and usage |
| Positive/negative references | Planned | Label style-specific acceptance and rejection examples; separate authentic evidence from synthetic illustrations |
| Physical plausibility and visual quality criteria | Partial concepts; evaluation system planned | Define observable, context-specific criteria and documented exceptions; validate with reviewed examples |
| Knowledge graph | Partial: 176 editorial relations, 23 candidate relations | Verify relation types, endpoints and assertion-level sources; keep unresolved candidates separate |
| Unified registry access | Planned; two SQLite databases and separate CLIs available | Implement stable shared API, exact ID resolution, explicit unknown/ambiguous responses and integration tests |
| Multimodal search and retrieval | Planned | Asset storage, metadata index, optional embeddings, rights-filtered retrieval and image/video/audio access tests |
| Reference conditioning and visual critique | Planned | Provider capability adapters, verified reference packs, project-level identity locks and reproducible evaluation reports |
| Licensing and provenance audit | Partial | Source-by-source terms and per-asset eligibility, attribution, capture metadata and processing lineage; no unknown rights sent to generation |
| Source acquisition and refresh | Partial | Record source snapshot date/version/license, attempted imports, successful/failed row counts, deduplication and coverage gaps |

## Priority order

1. **P0 — evidence integrity:** stabilize IDs; reconcile camera identities; verify sources, licensing and current counts. Preserve previous snapshots.
2. **P1 — visual grounding:** acquire authentic camera output, lens samples, visual styles, lighting, color and shot examples. Index actual bytes and their rights; establish representative positive and negative examples.
3. **P2 — multimodal library:** motion, acting, blocking, transitions, animation, sound and physics examples. Extend vocabulary by documented source scope, not quota.
4. **P3 — agent integration:** unify retrieval and reference-pack assembly; integrate only supported conditioning mechanisms; test end-to-end quality gates.
5. **Ongoing — coverage audit:** review source inventories and gaps, version new snapshots and never label pending imports as available.

## Release definition of done

For each declared scope, record authoritative sources and their versions, in-scope entries, imported and excluded entries with reasons, unresolved identities, missing required fields and nonapplicable fields, source verification status, and media byte/rights validation. A release is complete against its scope only if all required checks pass and all exclusions are documented. Universal completeness is not claimed.

## Known blockers in initial snapshot

Bulk external downloads failed in the original authoring environment. Only source indices, selected data snapshots and import adapters are included. No authentic JPG/MP4/WAV reference bytes are bundled; the public repo now contains 94 synthetic WebP pose references and 38 explanatory SVGs. Live imports, RAW preview extraction, vector search, multimodal inspection, provider integration and automated visual critique have not been demonstrated end to end. Some legacy definitions and relations are editorial rather than independently verified. Some supporting documents retain legacy prompts and fields; they are archival, not required for the informational library.