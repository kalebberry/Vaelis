# Generative composition context — exploratory Phase H

Date: 2026-12-28
Baseline: `1479f138952e934b004b05a2135e75057f9208c5`
Status: experimental, unvalidated creative hypothesis. No Core or release changes.

## Motivation and evidence

The Studio Eien design sessions produced more satisfactory editorial compositions after the user supplied visual references and iterated on full-page mockups. This is a qualitative user observation, not a controlled comparison: model, tools, context and feedback differed. Original reference images are not bundled or independently re-inspected for this report.

Phase D4 recorded zero direct reads of the composition guide across 12 sessions, although related principles were available elsewhere. Round 03 reported 18–40% fewer project-authored layout declarations across Vaelis conditions, but subjective visual averages did not establish superiority. See [D4](phase-d4-skill-behavioral-evaluation.md) and [Round 03 synthesis](phase-e2-round-03-final-synthesis.md).

## Treatment

Refine existing context only: retrieve the composition guide for open-ended tasks, interpret supplied visual evidence before fixing geometry, consider page-level relationships, explore arrangements through Core primitives, and critique the rendered whole. Keep native CSS interoperability, domain routing, fast-path, strict API contracts and accessibility intact. No new ratios, templates, aesthetic mandates or requirement to ask the user for approval.

Distilled observations: a visual anchor can arrive later in reading order; shared alignment can connect different geometries; a quieter passage may provide contrast; multiple images can form a single relational group; empty space can clarify grouping. These are options, not preferred patterns. Dense functional interfaces may require stable repeated geometry.

## H2 — The Forgotten Kingdom (human-guided exploratory specimen)

Approved by the user after eight revisions on 2026-12-28. Brief: fictional fantasy game landing page, editorial, atmospheric, premium artbook; mythic/ruined worldbuilding and a Discover the World action. Three user-supplied visual references were inspected in the conversation: a landscape editorial layout sheet (variable scale and shared anchors), a desktop/mobile travel wireframe (media grouping and responsive adaptation), and an Attack on Titan narrative prototype (layered hierarchy and pacing). Reference images are not republished here. The specimen used gradient plates, a ten-track narrative structure and a six-track landscape group, with native CSS for typography, vertical alignment and responsive exceptions.

| Finding | Human feedback and refinement | Transferable guidance |
| --- | --- | --- |
| H2-001 | Hero imagery and sections felt too close; expanded narrative intervals | Distinguish within-group, between-group and section spacing |
| H2-002 | Header links and button did not share a vertical line; centered the nested flex group | Choose cross-axis alignment explicitly; inspect peers |
| H2-003 | Field journal groups needed modest vertical separation without splitting the composition | Preserve relational grouping while separating groups; avoid overlap |
| H2-004 | Quote dividers made whitespace look like missing content; removed redundant rules | Use boundaries only when they clarify structure |
| H2-005 | Closing title and action needed separation | Give actions a perceptible pause while preserving association |
| H2-006 | Chronicle title and copy needed a more comfortable reading interval | Scale heading-to-prose spacing to typography and context |
| H2-007 | Stacked phone content needed more room than the desktop gutter provided | Reassess vertical intervals after responsive reflow |

The final revision received positive qualitative user feedback. Earlier conversation reported Chromium containment checks at 320, 390, 430, 768, 1024 and 1440 px. These are historical session observations, not newly executed repository verification. The specimen used a transcribed subset of Core v0.3.0, not the full distribution; no Core limitation was identified in that subset, but full-distribution compatibility remains unverified. The local HTML/screenshots are not included in this commit. This is a single human-guided example, not evidence that a revised skill improves independent agents. The seven findings are condensed into existing composition guidance and critique rather than added as mandatory aesthetic rules.

## H3/H4 — Elowen Atelier: transfer and surface exploration

The same conversation produced a new fictional illustrator portfolio that the user approved on the first presented revision. This is qualitative transfer within shared context, not an independent trial; the briefs differ and no controlled baseline was run. The subsequent surface specimen retained spatial geometry while introducing CSS clipping, arched framing, contained overlapping plates and paper-like layers. Rover supplied a real-art version using five artworks attributed to the Metropolitan Museum of Art as public domain in the specimen; the user responded positively. Actual rights should be checked against the source records before publication. The conversation reported browser containment checks; these are historical observations, not tests rerun in this commit. Earlier specimens used an offline Core subset. Motion has been proposed but not yet implemented or validated in this study.

Hypotheses distilled: rehearse the composition using Core before polish; critique the rendered whole; treat surface and motion as separate optional expressive passes; judge real artwork crops on actual subject matter; ensure the static experience works with motion disabled. Do not make the editorial aesthetic, masking or animation mandatory.

## Three-round transfer evaluation — protocol (not executed)

Freeze the context commit and use the complete unchanged Core distribution. Three fresh non-game-interface briefs: (1) contemporary architecture practice, (2) expressive illustration exhibition, (3) botanical travel editorial. Each round should independently interpret a suitable reference, rehearse in actual Core markup, self-review and refine, integrate rights-cleared real imagery, apply justified surface treatments, add motion only if useful, and verify desktop/tablet/mobile plus keyboard and reduced motion. Save initial and final HTML, screenshots, reference/asset provenance, critique and changes, Core usage, authored layout declarations, technical results and limitations. Record which guidance was actually retrieved and any human intervention. Keep experiments separate from main and do not revise the treatment mid-series. Rover and ChatGPT should independently author or review where their actual capabilities permit; disclose shared context, inability to delegate, or missing render tools rather than simulate independent agents. Compare across briefs for repetition, hierarchy, spacing, alignment, surface restraint, motion purpose and responsive continuity; use the existing rubric without claiming objective aesthetic scores. Report all three rounds, failures included. This is exploratory transfer, not a controlled superiority claim.

## Next evaluation (not executed)

Use a fresh unfamiliar brief and permitted visual references. Compare baseline and treatment with the same model, Core, references, content, tools and budget. Include an open-ended multi-section task and a functional interface or local edit to check regression. Use independent sessions and record actual reference retrieval, reference interpretation, Core usage, authored layout declarations, screenshots at desktop/tablet/mobile, technical validation and human critique. Evaluate reference transfer, page rhythm, hierarchy, originality and correction burden separately from engineering checks. Do not reward asymmetric layouts or maximizing Vaelis attributes by default. If possible compare with a no-skill/Core-only condition using the same references; retain historical reports unchanged. Treat small samples as exploratory.

Do not publish updated skill archives or bump versions until review and validation establish whether this treatment should ship.
