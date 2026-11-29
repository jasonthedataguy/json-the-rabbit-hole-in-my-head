# Living Paper World · Three Meeting Theory · S01 v0.1

**State:** Candidate digital-reading experiment / editorial review only. Not author-approved, release-approved, or publicly verified.

**Accountable book chapter:** `three-meeting-theory`, v2 Chapter 18 (original edition Chapter 15). Technical/visual derivative for JS review; JP retains manuscript, canon, edition and publication approvals.

**Source base:** `jasonthedataguy/json-the-rabbit-hole-in-my-head` at Git revision `32a035d178cc52d7d75873e0f0c82234789eaf11` (before this experiment). Selected manuscript `source/approved.md`, SHA-256 `b5b27a3d38118db90eb440f12b095a44fc66a73e631e7ca1f5f232b4c65651c2`. This experiment does not change that manuscript, chapter identity, book metadata, rotating portal, or its supplied art masters.

## Proposed reading experience

S01 visualizes the *hypothetical* first encounter in the paragraph beginning `Lần gặp đầu tiên,` using one wide, horizontal open-book city world in two reader-selected frames:

- **Before:** the girl enters from the left walking right; the boy enters from the right walking left.
- **After:** the boy has continued left and the girl has continued right; their positions are swapped. They do not stop, turn, look back, or recognize one another.
- **Caption:** `we are just background characters`, quoted from the selected manuscript. No new narrator or memoir event is added.

These are separate AI-generated stills, **not** a motion sequence or clean animation rig. The sunflower-yellow dress is a proposed visual motif borrowing the chapter's closing hope, **not a factual claim that she wore it in an actual first encounter**. The world is a paper-theatre proposal: blue night, connected city façades, street, and an open horizontal book. The unchanged S00/cover portal remains a separate visual system.

### Assets and provenance

| Stage | Versioned source | SHA-256 |
| --- | --- | --- |
| Before original, AI-generated PNG | `artwork/source/concepts/s01-v0.1/before.png` | `ba7f2416f6fb133ff6c49ab96f9ca4824b12fa2f4b5b866fdb95687dde375029` |
| After original, AI-generated PNG | `artwork/source/concepts/s01-v0.1/after.png` | `29e9901ecd64f5ede8b1eb79beb6a0017103cab4b51846e6111492636e8b2d95` |
| Before reader export, WebP 1672×941 | `artwork/exports/world-s01-v0.1/before.webp` | `21ec59d42978a753efaf67587f7b2e9b6a934b39393348f52831897ee727f900` |
| After reader export, WebP 1672×941 | `artwork/exports/world-s01-v0.1/after.webp` | `db0197d99b3c62f99250eaa6120d320f4185c936cd0929210ee70b8cadc2a358` |

The WebP derivatives were optimized from their corresponding PNG concept files. The reader integration is declared in `shared/web/digital-art.js`, inserted by `shared/web/app.js`, and styled in `shared/web/style.css`. Source-to-public build mappings live in `shared/assets.json`. The existing chapter `inline.webp` remains preserved and addressable in the asset registry.

### Review and release gates

1. **Editorial:** author judges whether the book-world aesthetic, characters, dress motif and manuscript-anchor placement fit the chapter. Proposed only until explicit author selection.
2. **Continuity:** if approved for further production, create a controlled motion/asset rig or consistent scene plates; the two stills alone are insufficient to certify moving shoulder-to-shoulder choreography.
3. **Technical:** verify desktop and mobile layout, before/after button accessibility, build and source integrity tests.
4. **Release:** separately approve the exact asset version, audience and deployment; no merge to public `main` or production deployment is implied by this experiment.

**Next:** seek explicit author approval or change requests for S01 before producing S02 (the second encounter) or expanding across the book. Do not represent unapproved generated frames as factual memoir illustrations.
