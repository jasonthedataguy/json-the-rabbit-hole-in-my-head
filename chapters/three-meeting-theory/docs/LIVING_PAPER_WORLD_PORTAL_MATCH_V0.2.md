# Living Paper World · Portal-aligned S01/S02 v0.2

**Status:** Candidate digital-reader artwork and integration, technically produced for review. **Not** author-approved exact images, release-approved, or publicly verified.

**Book identity:** `three-meeting-theory`, editorial Chapter 18, original Chapter 15 in `.json — The Rabbit Hole in My Head`. JP retains manuscript, canon, edition and release authority; these are technical/visual derivatives.

**Source revision:** Draft PR #15 branch at `1c9036603a16884f2a2f3b90959189441df04be1` before this v0.2 change; canonical `main` was `32a035d178cc52d7d75873e0f0c82234789eaf11`. The exact selected manuscript remains `source/approved.md`, SHA-256 `b5b27a3d38118db90eb440f12b095a44fc66a73e631e7ca1f5f232b4c65651c2`.

## Production decision / author direction

- **Event ID:** `JP-TMT-PORTAL-CONTINUITY-20261130-01`
- **Actor / evidence:** Jason (founder/author), project conversation 2026-11-30: “maybe you should rebuild the S1 S2 and keep the portal”.
- **Requested experimental direction:** Preserve the *existing* Three Meeting Theory portal and instead rebuild S01/S02 illustrations around the same illustrated world. Maintain the separately approved sunflower-yellow dress motif from S01 (`JP-TMT-S01-DRESS-20261130-01`). This request is not approval of the produced scenes.
- **Outcome:** Four new v0.2 candidate frames, with v0.1 retained untouched. The reader's two scene pairs point to v0.2 in this draft branch. Their exact image bytes, characters and public publication are **not** implicitly approved by this design instruction.
- **Next:** Author review and desktop/mobile QA, then separately scoped exact-version release authorization if selected. Do not merge or deploy as a consequence of this production step.

## The original portal stays locked

All five existing Three Meeting Theory portal/hero assets remain byte-for-byte unchanged:

| Role | Source in `shared/artwork/digital-book/three-meeting-theory/` | SHA-256 |
| --- | --- | --- |
| Main book circular ring | `mainBook.webp` | `486273a870b1baac50d4f0f8dcd78dcc74c620b78d571cdafe5b357a97810b74` |
| Chapter map ring | `map.webp` | `bd606a107dff1178daea391fe6d74f2747da70de3071d1f80c38efb4c76f004d` |
| Opening portal with observer | `opening.webp` | `2de3cf2d019837a17dabbc7470ee4189c16f7b6acfe16cc525ec58bf1b8e1df4` |
| Existing reader hero | `hero.webp` | `19c7af3842bd6df2dec064395846d8412af62535f4ef568490bb7c1c7afbfdba` |
| Stationary main-book centre | `centre.webp` | `37a0a022daaffc19a749c103f2356eefa4b0f787cc46a5f736fd83e795b754ad` |

The rebuilt story world follows the portal's original coral-reflecting river and stone bridge, Paris/NY imaginary skyline, red-awning café, warm lamp posts, paper photographs, petals, flight trail and layered handmade ink-paper textures. It is a **hybrid imagined city**, not a factual memoir location.

## Four candidate frames

All original AI-generated PNGs are 1672×941; the corresponding WebP exports are optimized screen derivatives. The built-in image-generation tool was used, with the original portal hero as the authoritative style/world reference, S01's prior composition as only a blocking reference, and each new frame as the continuity reference for its successor.

| Scene | Original PNG (relative to chapter) | PNG SHA-256 | Reader WebP SHA-256 |
| --- | --- | --- | --- |
| S01 before | `artwork/source/concepts/s01-v0.2/before.png` | `d3176b1dd4045b6794a60ed1e931336626dd45d6456fc6bcf30e294af4978e4d` | `4555c95e61136b122ec96f8e92d8b2a4b30bba6b45b0232924bc177347daa116` |
| S01 after | `artwork/source/concepts/s01-v0.2/after.png` | `58e4883a81c0b84f6bc81114ef4c6443801d064780c9c192eb816dc8f45e35d7` | `647a2be4b798fbc8a475ba0c418fdb2b5eb60a8c4631c002ec610aae086bb297` |
| S02 spark | `artwork/source/concepts/s02-v0.2/spark.png` | `0bf32e4d8b6ec8fc1945c39f035fc3eac6a90078766ea3d70418c0af62fec32f` | `d1cdfa0ef0b28bc3098cae531b6f2c24cc4580ecc9081d9f6138ede2e7c3af57` |
| S02 bad timing | `artwork/source/concepts/s02-v0.2/bad-timing.png` | `9a56345758c80d4a74333beae65645ac32594f91a07656c47786fdfcf48d9195` | `8f099c64296b649ae2280ab13667dd4362242023b47b73499607429e87ac6e4e` |

The WebP files are in `artwork/exports/world-s01-v0.2/` and `artwork/exports/world-s02-v0.2/`, with corresponding public build paths in `shared/assets.json` and reader roles in `shared/web/digital-art.js`. The v0.1 source and exports are retained for provenance and rollback.

### Story fidelity

- **S01:** Before: the woman in yellow approaches from the left walking right; the boy approaches from the right walking left. After: their positions are swapped, and neither stops or looks back.
- **S02:** A hypothetical shared map at the *existing portal's café* suggests a real spark. The same table with two cups and a sunflower remains as the characters separate, suggesting bad timing. The café is a poetic visual interpretation; the manuscript does not assert such a meeting happened.
- **S03:** Not authored or depicted by these new frames. The manuscript's waiting/uncertainty is not replaced by an invented completed third encounter.

### Review gates

1. Confirm portal-matched geography/materials, consistent characters, wardrobe and scale; check that the book's horizon and page gutter remain coherent across frames.
2. Verify both `S01` and `S02` reader frame toggles on desktop and mobile and screen-reader/keyboard semantics.
3. Build, link-check and test the source without changing the original manuscript or portal hashes.
4. Seek separate author selection and release scope before merging or deploying; four stills are not a tested motion rig.
