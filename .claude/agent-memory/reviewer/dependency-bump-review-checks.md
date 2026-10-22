---
name: dependency-bump-review-checks
description: How to review a lockfile/packageManager bump card (T-32-1) while other agents have WIP lockfiles in the same repos
metadata:
  type: feedback
---
2026-10-10 T-32-1 (approve):
- Other cards' uncommitted package.json/pnpm-lock.yaml sat in backend/web/floor. Test the committed state: `git archive HEAD | tar -x` each repo into scratch *siblings* (link:../invai-contracts resolves to the scratch copy), then `pnpm install --frozen-lockfile` there. Never install in a working tree with someone's WIP.
- packageManager hash proof: `npm view pnpm@X dist.integrity`, base64 -d | xxd -p = hex. Corepack 0.34 probe with a fresh `COREPACK_HOME`: good hash gets past verify (then fails on pnpm 12 layout, known); a 1-nibble-wrong hash prints "Mismatch hashes".
- Lock movement: `git diff origin/main HEAD -- pnpm-lock.yaml | grep -E '^[-+]' | grep -v '^[-+][-+]' | grep -v <pkg>` must leave only the integrity pair.
- Generated ignore files: `python3 invai-infra/scan/ignores.py check-ci <ignores.json> <ws>` proves no drift; mutate `trivy_yaml` in a scratch copy of scan/+scripts/ to prove scan.test.sh still goes red.
**Why:** full AC evidence in ~15 min without disturbing parallel cards. **How to apply:** any manifest/lockfile/supply-chain card.
