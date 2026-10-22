---
name: imaging-review-checks
description: Checks that caught real defects in invai-imaging reviews (photo/scene routes): header, bench env, halo probe, inch ratio, scene-lock drift probe
metadata:
  type: feedback
---

- Imaging routes need the `x-imaging-secret` header; `/health` is open.
- Running a bench or probe script in-process needs `PYTHONPATH=.` and the test env (`STORAGE=local LOCAL_STORAGE_DIR=<scratch> IMAGING_DEV_ENDPOINTS=true`), else the helpers' ROOT and the app's storage differ ("file not found" 422).
- Strict-white probe: feed a near-white halo and check the preset's pure-white rule.
- Inch-ratio sanity: when a design "looks too big", compare print box px / ppi against the inches asked.
- 2026-10-03 T-27-2: for lock checks, the fail-path tests only monkeypatched the compositor; the realistic drift (provider art inside the print box, outline intact) passed check 2 at 0.86-0.94 because the shade field and the de-shade share the same frequency band. Always probe the realistic adversarial input yourself and look at a crop of the printed region, not just scores.

**Why:** scores and both-ways unit tests can all be green while the control doesn't guard the case the card was written for.
**How to apply:** on any "check/lock/guard" card, build the adversary the production input would produce (not the test helper's), run it through the real route, and look at the output.

- 2026-10-03 T-27-2 r2: imaging TestClient probes need all three test env vars (STORAGE=local LOCAL_STORAGE_DIR=<scratch> IMAGING_DEV_ENDPOINTS=true); missing STORAGE=local gives 422 "file not found" that looks like a code bug. Gate-off proof without touching the repo: a pytest plugin file with an autouse monkeypatch fixture loaded via PYTHONPATH + `-p`.

- 2026-10-12 T-37-1: red-on-base for pytest without git worktree: `git archive <sha> | tar -x` into /tmp, copy HEAD test file in, run `<repo>/.venv/bin/python -m pytest -p no:cacheprovider` from that dir; mutate the copy (python str.replace) for rule mutants. For per-frame flags, check the inputs are computed before the preset `_frame` call (preset independence).

- 2026-10-12 T-38-1: for mask/sim cards, run the sim at its DEFAULT settings too, not only the variant the report quotes (default tone exited 1 with 6 unexpected); compare the soft oracle row vs the obedient row per garment before accepting "it's the check, not the mask". A print-box-union mutant survived because the box sits inside coverage: probe for equivalence before calling it a gap.

- 2026-10-12 T-39-1: for diagnostic scripts with pre-registered verdict thresholds, rerun the script with the ORIGINAL values (scratch copy, sys.path pointed at the repo) and count label moves; "toward undecidable" post-hoc changes still flipped 3 of 6 headline frames from redrawn, which the README's conclusion hid. Also grep app/ constant comments for margins the new sweep disproves (stale safety claims).

- 2026-10-12 T-40-2: for sweep-calibrated guards, run your own sweep slice with the script's DEFAULT garment list (author swept tee/hoodie only; tank narrow10 measured 0.021 in, below the comment's "0.76-3.5" claim) and diff overlapping rows against the author's TSVs (stale reasons column from an earlier threshold). AST-diff top-level defs/constants old vs new to prove "check 2 byte-identical" in one step.

- 2026-10-13 T-42-4: for mask-measuring checks that downscale big files, compare the shrunk path against the same file's native mask fed to the same function (fair control); dot grids with 0.02 in gaps at 22x60 exposed a 1-px candidate dilation that bridged separate shapes into a false ERROR. Make probe art with margins (embed the replicated tile), or cropped edge slivers give misleading results. In zsh, `${=a}` word-splits a loop var; `bash -c` with a for-loop got blocked by the rm safety check.

- 2026-10-13 T-42-4 r2: for "top-N components" caps, check the sort key vs the severity key: keep[:300] by longest run let 300 warn lines hide an error hairline (warn, wrong width). Probe N-1/N/N+1 on HEAD and base to tell regression from pre-existing. Connectivity changes: mutate to 4-connected and probe a 1 px 45-degree hairline (only a budget test caught it).

- 2026-10-13 T-46-4: imaging has no logging config (plain `uvicorn app.main:app`), so `invai.imaging` INFO lines are dropped (root WARNING); a caplog test with `at_level("INFO")` passes anyway. Probe: dictConfig(uvicorn LOGGING_CONFIG) then `isEnabledFor(INFO)`. For worst-first caps, also probe a crowd of ERROR-level lines hiding a thinner one (width, not verdict, goes wrong).

- 2026-10-13 T-52-3: when a test's reference is built by the same `compose` (swapped maps), formula-constant mutants survive; prove "unchanged for other garments" by importing the base photos.py via `git show <sha>:app/photos.py` + importlib and byte-comparing compose output, no worktree needed for that probe.
