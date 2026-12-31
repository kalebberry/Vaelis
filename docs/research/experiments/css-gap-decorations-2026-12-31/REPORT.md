# Vaelis experiment 01: CSS gap decorations

- Status: complete, exploratory; December 31, 2026
- Origin: Dec 30 [Vaelis Research & Experimental Review](https://chatgpt.com/scheduled/automation/Automation_54bb9ad920dc819195b8208d7b8a04dc), section “Native CSS gap decorations”; Kaleb explicitly requested the test in this conversation.
- Baseline: [Vaelis main ff831897](https://github.com/kalebberry/Vaelis/commit/ff831897cb9c1cf6e6ada7426d6694159ea05053), Core v0.3.0 from public/downloads/vaelis.css, SHA-256 `9f64b133c826fcd8b604b5939f6fd39319a63b9180e0019b77767d4c635782ed`. The full distribution is embedded byte-for-byte in index.html with its MIT notice, and also supplied separately.
- Scope: original standalone HTML/CSS fixture, not a Core or skill modification. No external image assets or dependencies in the page.

## Question
Can native row/column rules simplify decorative separators in Vaelis layouts without changing content geometry? Compare against ordinary per-cell borders for a spanning grid, nested column subgrid, and wrapping flex group.

## Method and evidence
Open index.html, switch Auto / Native / Borders, and move the width slider. The specimen uses the actual `vl-grid`, `vl-cols="custom"` and `vl-subgrid="cols"` primitives. Native rules are gated on `row-rule` support; otherwise the cell-border treatment remains. Borders are deliberately at cell edges, whereas native rules are centered in gutters, so this is not a pixel-identical comparison. No JavaScript is used to draw rules.

Chromium 152.0.7977.0 was run headless using Playwright. Five viewport widths (320, 390, 768, 1024, 1440) passed overflow and JavaScript error checks in both modes. Keyboard radio selection and range input passed. A further 45 combinations (3 viewport widths × 5 maximum specimen widths × 3 modes) stayed contained. Pixel checks verified a painted grid gap and subgrid gap, an uninterrupted spanning heading, and aligned subgrid tracks. Actual screenshots are in evidence/. The Core byte check passed. See verification.json and detail-checks.json. Screenshots are full-page browser captures, not mockups.

## Self-critique and refinements
The first version suppressed rules on the nested subgrid, leaving the gap between its two children blank. Parent rules do not fill the interior of a spanning child. Restoring rules on the subgrid fixed the missing separator; the pixel check confirms it. The first mobile fallback selector also leaked a cell border into native mode, creating a double line. Narrowing the native border reset removed it. The final mobile screenshot shows a single line.

## Interpretation and limits
Native rules provide cleaner centered separators and handle wrapping without hand-maintained edge selectors in this fixture. They are decorative and do not replace semantic grouping or change gap sizing. The fallback looks different and needs its own responsive edge rules. This is one small fixture, not a performance benchmark or accessibility certification. Firefox, Safari, Edge, older Chromium and screen readers were not run; CSS feature detection is not proof of identical rendering across engines. No controlled comparison of authoring effort was performed.

## Recommendation
**Experiment** at project level, not a new Vaelis API. Keep ordinary borders when boundaries carry meaning or when consistent cross-browser appearance matters. Use `@supports (row-rule: 1px solid red)` for decorative enhancement, then verify spanning items, nested subgrid, wrapping, narrow widths and contrast in target browsers. Do not add a dependency or change canonical Core/skill on this evidence.

## Sources
- [CSS Gaps Module Level 1](https://drafts.csswg.org/css-gaps-1/) (living draft; not a stable interoperability guarantee).
- [Chrome: Gap decorations now available in Chromium](https://developer.chrome.com/blog/gap-decorations-stable) (Chrome and Edge 149 onward per vendor).
- [MDN: row-rule](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule) (not Baseline).
- [Vaelis MIT distribution](https://github.com/kalebberry/Vaelis/blob/ff831897cb9c1cf6e6ada7426d6694159ea05053/public/downloads/vaelis.css).

## Reproduce
Serve this directory locally or open index.html. The test scripts require Python, Playwright, Pillow and a Chromium executable. Update the executable_path in verify.py and verify-detail.py for your installation, then run both. Screenshots and JSON are written into evidence/. No repository production files were changed.
