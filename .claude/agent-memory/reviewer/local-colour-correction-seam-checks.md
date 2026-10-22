---
name: local-colour-correction-seam-checks
description: Imaging colour fixes applied to a patch (print area + feather) must be checked for a seam against the untouched scene around it; probe recipe (T-49-5)
metadata:
  type: feedback
---

When a scene/composite fix corrects colour only inside a restored patch (print area + margin feather), measure the seam: ΔE00 between the patch body and the scene garment just outside the feather, fix on vs off. T-49-5 r1: blank ΔE fell 11.4 -> 0.95 but the seam rose 0.1 -> 10.5; the author called it "accepted trade-off" with no ruling -> blocking on AC "without a visible seam".

**Why:** per-region metrics (blank ΔE) and mutants all go green while the user-visible result (white rectangle on a cream shirt) gets worse.

**How to apply:** probe from the main repo read-only with `.venv/bin/python -I script.py` (sys.path insert "." and "tests"), monkeypatch module constants (e.g. BLANK_TINT_DE_MAX=1e9 = fix off) in-process; `scene_helpers.perturbed(gain, tint)` gives uniform casts; `_frame()` gives framed maps + crop. Also byte-compare `render_base` PNG base vs HEAD (git archive) to prove "blank-only renders unchanged". Related: [[imaging-review-checks]].
