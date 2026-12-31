# Provenance addendum: CSS gap decorations

This is a clarification of the completed study, not a new experiment or browser run.

- The bundled `vaelis-core-v0.3.0.css` at commit 2d643b28391cc61a4023360e27016b9e8ec6f135 has CRLF line endings (676 CRLFs). Its Git blob is debfbe4b9558939107a3bd3e1f43d4b07a9edd29.
- The pinned canonical `public/downloads/vaelis.css` at ff831897cb9c1cf6e6ada7426d6694159ea05053 uses LF; its blob is b5c6bfd41140ce72a54a0ee2f6a0c5a8b0d74146.
- Direct byte content differs. After normalizing CRLF to LF, the full CSS content including the MIT notice is equal. Describe it as unchanged CSS content, not byte-identical to the canonical Git blob. The fixture's byte check is against the bundled file.
- Inspection of the saved verification JSON confirms matching measured widths, scroll widths and track strings for native versus border modes at 320, 390, 768, 1024 and 1440 px, with no recorded JS errors or document overflow. These are saved Chromium results, not a new browser run or cross-browser certification.

Baseline: https://github.com/kalebberry/Vaelis/blob/ff831897cb9c1cf6e6ada7426d6694159ea05053/public/downloads/vaelis.css

Original report and evidence: https://github.com/kalebberry/Vaelis/blob/2d643b28391cc61a4023360e27016b9e8ec6f135/docs/research/experiments/css-gap-decorations-2026-12-31/REPORT.md
