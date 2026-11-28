# Sutradara Knowledge Library

**A provider-independent, multimodal source of truth for agentic audiovisual production.**

Status: initial repository snapshot (v0.1.0). Language: English. This is an informational registry and reference library, not a machine-learning training dataset. Coverage is open-ended and incomplete. The current databases are usable for lexical retrieval, but the multimodal reference pipeline is not yet operational end to end.

## Purpose

A video agent should not rely on ambiguous words such as “cinematic”, a camera brand, or its pretrained associations alone. It should retrieve factual knowledge, inspect real reference media, distinguish intended visual features from unwanted ones, and carry those decisions into generation and quality control. The user owns the creative intent; the library supplies evidence; the agent reasons; the generation provider executes. No reference guarantees that a generative model can reproduce a physical camera or a particular look.

## Public release scope

This public repository contains documentation, operating contracts, reference schemas, two licensed upstream camera catalogs, 94 actual synthetic pose reference images, 16 Lensfun XML catalogs, and 38 original optics and lighting diagrams. See [camera upstream sources](registries/camera/upstream/README.md), [pose gallery](registries/pose/GALLERY.md), [lens registry](registries/lens/README.md), and [lighting registry](registries/lighting/README.md). The full local inventory below is not the public inventory. The mixed-source normalized camera and audiovisual databases and legacy snapshots remain unpublished pending redistribution review. No authentic photographic or motion reference media have yet been published. The lens index builder is published but has not yet been executed in this release. Quick-start commands referencing withheld components require the local bundle.

## Current public inventory

| Component | Published scope |
| --- | --- |
| Camera upstream catalogs | OpenMVG: 3,639 rows; CrateCamDB: 341 entries (including non-camera entities) |
| Human Pose | 94 poses, 94 WebP images, 406 indexed views |
| Lens hardware | 965 Lensfun profile elements in 16 XML files, not unique models |
| Optical characteristics | 18 concepts and 18 SVG diagrams |
| Lighting | 20 setups and 20 SVG diagrams |
| Authentic photography and video | Source indices only |

## Current inventory (initial full local snapshot)

| Component | Included | Status |
| --- | --- | --- |
| Audiovisual Registry v5 | 3,131 canonical records, 36 registries, 221 legacy domains, 285 category combinations | Searchable; coverage incomplete |
| Audiovisual relationships | 176 editorial relationships, 23 candidate relationships, 79 legacy redirects | Partial; candidates are not established facts |
| Audiovisual source index | 45 source references | Primarily domain-level, not assertion-level verification |
| Camera Hardware Registry v4 | 794 exact-normalized brand/model identities, 45 brand labels, 829 source observations | Partial; aliases and variants need review |
| Camera specification coverage | 18 models with manufacturer-documentation records; 11 with recording-mode data | Sparse; missing means unknown |
| Camera visual reference index | 29 source records: 3 reported SOOC JPEG sources, 14 CC0 RAW sources, 12 cinema footage sources; 20 linked models | Indexed only; no downloaded JPG files |
| Visual Style Knowledge Base v2 | 820 style and attribute labels | Legacy supporting snapshot; no verified local examples |
| Audiovisual Knowledge Base v4 | 3,165 English-defined records | Legacy supporting snapshot |
| Global Video Taxonomy v1 | 756 types, 630 facets | Legacy supporting snapshot |
| Retrieval | SQLite FTS5, JSON, CSV, Python CLI | Operational lexical search; no vector search or agent API |
| Visual and motion library | Asset contract and storage conventions | Planned; zero bundled reference image/video/audio files |
| Visual critic and generation integration | Workflow policy | Planned; not implemented |

Counts are from the component manifests and validation reports. Supporting releases overlap the canonical registry; their counts must not be added together. Structural tests are not proof of global coverage or factual verification.

## Architecture

```mermaid
flowchart TD
    B[Creative brief] --> A[Director agent]
    A --> K[Knowledge registry]
    A --> R[Reference retrieval]
    R --> V[Visual / motion / audio assets]
    K --> I[Inspect and compare evidence]
    V --> I
    I --> L[Lock visual identity and reference pack]
    L --> G[Image / video generation]
    G --> Q[Visual critic and continuity checks]
    Q -->|Reject and correct| G
    Q -->|Approve| O[Production output]
```

The initial local bundle implements a basic lexical retrieval layer; this public repository currently exposes upstream data, reference images, diagrams, and a lens index builder. Reference retrieval, multimodal inspection, provider conditioning and automated critique are intended architecture, not shipped features.

## Repository layout

```text
sutradara-knowledge-library/
├── README.md                       # project overview and status
├── AGENTS.md                       # agent operating rules
├── ROADMAP.md                      # explicit remaining work and acceptance gates
├── RIGHTS.md                       # source and asset rights policy
├── BUNDLE_README.md                # original bundle documentation
├── manifest.json                   # preserved original component manifest
├── registries/
│   ├── audiovisual/               # canonical vocabulary, SQLite, JSON, Python CLI
│   └── camera/                    # hardware observations, source index, importers
├── support/                        # archival snapshots; not independent canonical data
│   ├── visual_style/
│   ├── knowledge_base/
│   └── video_taxonomy/
├── assets/README.md                # storage conventions (no media files yet)
├── schemas/reference_asset.schema.json
├── docs/REFERENCE_WORKFLOW.md
├── scripts/validate.py             # integrity and inventory checks
└── .gitignore
```

## Quick start (public repository)

Browse the galleries linked above. To build the lens profile index locally with Python 3.10+ and SQLite FTS5:

```bash
python registries/lens/build_index.py
```

The following legacy commands require the original local bundle, not just this public clone.

Python 3.10+ with SQLite FTS5. From the repository root:

```bash
python registries/audiovisual/registry_client.py registries
python registries/audiovisual/registry_client.py resolve 'Dolly zoom' --registry camera
python registries/audiovisual/registry_client.py search 'naturalistic' --registry visual_style
python registries/camera/query.py search 'ARRI ALEXA 35'
python registries/camera/query.py brands
python scripts/validate.py
```

Use canonical IDs rather than free-text labels in project records. Camera identity and recording-mode observations are separate from general cinematography concepts. The existing two SQLite files remain separate; no unified API is currently provided.

For optional external imports, read [the camera registry instructions](registries/camera/README.md). Network access and additional tools are required for media ingestion. Import adapters have not all been tested against live endpoints. Do not assume that an indexed URL corresponds to a successfully downloaded asset. Preserve existing exports before rebuilding.

## Knowledge domains

The audiovisual registry includes video types, genres, visual styles, story, directing, cinematography, camera technique, lenses, lighting, color, acting, blocking, character, production design, costume, materials, animation, motion, editing, VFX, audio, music, production, technical standards, culture, distribution, audience, topics, rights, accessibility, commercial content and AI production. See `registries/audiovisual/registries.json` for the actual namespace inventory and counts. The roadmap identifies additional hardware and deeper subject coverage.

## Five layers of knowledge

| Layer | Function |
| --- | --- |
| Declarative | Definitions, terminology, specifications and documented facts |
| Visual | Authentic still references and diagrams |
| Motion and audio | Clips, performances, camera movements, transitions and sound examples |
| Procedural | How to apply a concept under stated conditions |
| Discriminative | Positive and negative examples, acceptance criteria and known failure modes |

Every record should link to relevant evidence rather than require an arbitrary image. A still cannot establish temporal behavior, and a single photo cannot establish camera-specific color or noise characteristics. Negative examples must be labeled relative to the intended style: glossy rendering may be valid for one brief and invalid for another.

## Agent contract

1. Retrieve canonical concepts and source observations; disambiguate before selecting.
2. Inspect actual reference bytes when available. Never claim to have inspected an indexed URL or absent file.
3. Compare alternatives and record the desired features, the unwanted features, and the limits of the evidence.
4. Lock the visual identity at project/scene/shot level; maintain continuity across shots.
5. Build a reference pack with explicit per-asset roles, provenance and usage permissions.
6. Use only eligible reference media with a compatible provider. If conditioning is unavailable, state the limitation.
7. Compare generated output against the approved criteria and references; repair or reject deviations. Do not use generic “cinematic” as a substitute for observable requirements.
8. Record the release version, canonical IDs, reference asset IDs, decisions and evaluation outcomes.

See [AGENTS.md](AGENTS.md) and [Reference workflow](docs/REFERENCE_WORKFLOW.md). The reference contract is proposed and not yet wired into the legacy SQLite schemas.

## Data quality and contribution rules

- Use stable IDs, normalized categories, aliases and redirects; never silently reinterpret existing IDs.
- Separate manufacturer claims, independent measurements, editorial guidance and unknown values. Maintain conflicts and conditions.
- Prefer official technical documentation and reproducible observations. Cite assertions at field level where possible.
- Preserve original files, processing lineage, hashes, rights and capture metadata. Keep RAW, embedded JPEG, SOOC JPEG, ungraded log, display transforms and graded frames distinct.
- Store global references independently of project assets. Keep synthetic examples distinct from authentic evidence.
- Do not scrape or redistribute assets without appropriate permission; public availability is not permission to use an image as a generation input.
- Use the validation script for structural checks. For completeness, reconcile explicit source scopes and verify actual asset bytes; never infer coverage from record counts.

## Roadmap and completion criteria

See [ROADMAP.md](ROADMAP.md) for what exists, what is missing, priorities and measurable acceptance conditions. A scoped release may be called complete only after its defined source inventory and required fields pass audit. No release claims to contain every audiovisual fact or camera ever made.

## Rights

See [RIGHTS.md](RIGHTS.md). Existing upstream attribution and license notices are preserved. No blanket open-source or media license is asserted. Review third-party terms before publishing this repository or distributing its contents.
## Human Pose Registry (public)

[Human Pose Registry v0.1](registries/pose/README.md) · [Visual gallery](registries/pose/GALLERY.md). 94 English pose identities, 94 actual CC0 mannequin WebP files, 406 indexed upstream views. Synthetic pose references, not authentic human photography; additional views and real-world media remain pending.

## Lens and Lighting Registries (public)

- [Lens Registry](registries/lens/README.md): 965 source lens profiles, 16 original Lensfun XML files, 18 optical concepts and explanatory SVGs. Profile counts are not unique hardware models. CC BY-SA 3.0 applies to Lensfun data and its derivatives.
- [Lighting Registry](registries/lighting/README.md): 20 setup records and 20 explanatory SVG diagrams. Authentic photographic examples and fixture specifications remain pending.
