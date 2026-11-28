# Human Pose Registry v0.1

[Open the visual gallery](GALLERY.md) · [Machine-readable registry](poses.json) · [Coverage report](validation.json)

A curated English-language static pose reference registry for audiovisual production. Source: [Shisei](https://github.com/wquguru/shisei), CC0-1.0 images and data; original license is included in this directory. The upstream line-art images are synthetic mannequin illustrations, not authentic photographs or measurements of human biomechanics. Selected general-rated standard and upper-body entries, excluding chest-emphasis and suggestive/duo series. This is intentionally a partial human pose taxonomy, not a universal catalogue.

- 94 pose entries (69 full-body, 25 upper-body).
- 94 actual 900px WebP image files (one per pose; original bytes, Git blob hash matched upstream at import).
- 406 available upstream views, including front, three-quarter, side, above and below where present; 312 not vendored.
- Zero authentic photographic images or motion clips. See [authentic source index](authentic_sources.json).

## Agent contract

Resolve a pose record, read its description (null if absent), select the appropriate angle, and inspect the actual asset before generation. Use the reference for body configuration only, not identity, skin, wardrobe, lighting or camera look. A static drawing is not evidence of movement, balance or physically feasible transitions. Never claim upstream review is our own visual review. Verify anatomy, contact, support, balance, and match to shot intent. Treat references without available bytes as unresolved. Do not feed unknown-license media to generation providers.

## Next steps

- Import remaining angle views and additional real-world photographic references with per-asset license and provenance.
- Add everyday actions, gait phases, sports and occupational poses, hand gestures, multi-person blocking and motion references.
- Add body support, joint orientation, contact, balance, camera viewpoint, compatibility and evaluation annotations following human review.
