---
name: iam-policy-review-checks
description: How to review SST IAM permission changes (T-49-2): SST source to read, SDK .d.ts permission notes, textual-check survivors, MinIO limits
metadata:
  type: feedback
---
2026-10-13 T-49-2 A: SST task-role permissions are built in `.sst/platform/src/components/aws/fargate.ts` `createTaskRole` (Task and Service share it; `effect` capitalised into Effect). LogGroup there has `ignoreChanges: ["name"]`, so `logging.name` renames don't apply on a live stack.

**Why:** the AWS permission truth for each S3 call is in `invai-backend/node_modules/@aws-sdk/client-s3/dist-types/commands/<Cmd>Command.d.ts` (GetObject 57-62: no versionId needs only GetObject; DeleteObjects ~91: Deny of DeleteObjectVersion 403s null-version deletes). No web access needed.

**How to apply:** grep `*Command` + `VersionId` in backend s3 callers and imaging storage.py for the inventory; mutate the per-service spread with `.filter(s => s.effect === "allow")` — the textual check in files-iam.test.sh survives it. MinIO can't express ListBucketVersions/ACL denies; run files-iam-minio.test.sh with `</dev/null` (docker run -i).
