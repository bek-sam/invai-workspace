---
name: iam-review-minio-traps
description: S3 IAM review facts (MinIO vs AWS version actions, SST task role defaults) and macOS/zsh shell traps met in wave 49
metadata:
  type: reference
---
- 2026-10-13 T-49-2: on MinIO, a Deny of `s3:GetObjectVersion` also refuses a plain GET of a current object in a versioned bucket, and `ListBucketVersions` is authorized by `s3:ListBucket`. AWS GetObject/HeadObject docs: no versionId means only `s3:GetObject` is needed. So a local MinIO proof can't show current reads still work under the full Deny; ask for a staging download check.
- SST 4.17 `createTaskRole` (`.sst/platform/src/components/aws/fargate.ts:960-985`) adds only `ssmmessages:*`, so without `link`, the `permissions` list is the whole S3 grant (implicit deny covers the rest).
- Least-privilege check: compare each service's allow list with its real S3 calls (imaging `storage.py` never deletes or lists objects; migrate CLIs make no S3 call). See S-89.
- Shell: zsh treats `echo =====` as a command lookup (`=word` expansion) and fails; macOS has no `timeout` binary. Use the Bash tool `timeout` param instead.
- 2026-10-13 T-50-2: the files-iam static test anchors only `      permissions:` lines; a conditional `...(cond ? {permissions} : {})` spread or a taskRole transform passes it, and `files-iam:test` is not in `scripts/gate.sh`. Probe these escapes on any later IAM card.
- 2026-10-13 T-50-1: in a backend worktree `pnpm typecheck` tries to install (symlinked node_modules is "not a real directory"); call `./node_modules/.bin/tsc --noEmit` and `biome check .` directly. oRPC maps non-ORPCError throws to a generic INTERNAL_SERVER_ERROR body, so for PII the risk is the `app.ts` `unhandled procedure error` log (errorData), not the response.
- 2026-10-13 T-51-2: a CI job that references a deploy-key secret exposes it, through runner memory, to every step (pnpm install, tsc, biome), even with `persist-credentials: false`. Put secret checkouts in a job that runs no third-party code (filed as S-90). Boot `env.ts` with `env -i` and fake vars set on the command line plus `INVAI_SKIP_DOTENV=1`, never the `.env` file.
