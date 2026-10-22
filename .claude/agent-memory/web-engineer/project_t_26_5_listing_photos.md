---
name: project-t-26-5-listing-photos
description: T-26-5 listing-photos screen build notes - oRPC POST procedures queried fine, QA selector collisions found, blank-color dedupe pitfall
metadata:
  type: project
---

T-26-5 (wave 26) built `/listing-photos`: design pick -> analysis (poll) -> choose -> results grid -> approve/zip/attach.

- oRPC's `.queryOptions()` works for any contract procedure regardless of its `.route({method:"POST"})` annotation — the REST method only matters for the OpenAPI/REST facade; the RPCLink the web client uses always POSTs to `/rpc`. So a read-only POST proc (`photos.estimate`, `photos.analyzeDesign` while polling) is fine as a `useQuery`, not just mutations.
- `analyzeDesign` with `refresh:false` is safe to poll on an interval while `status==="pending"`: the backend returns the cached pending row's `jobId` without re-enqueuing or re-charging credits (only `refresh:true` or a non-pending/non-ready row re-charges).
- Found via a failing acceptance test: when a shop's blank colors come from multiple garment styles, two styles can share a color *name* ("White") with different hex codes — dedupe a color picker by lowercased name, not hex, or you render two checkboxes with the identical accessible name.
- Filed, not fixed (QA owns `e2e/**`): `getByRole("checkbox", {name:"White"})` strict-mode-violates against a sibling "On model (white)" checkbox under Playwright's default substring name match — needs `exact:true`; same pattern hit the FORBIDDEN page ("No access" + "You don't have access…" both match one `getByText` regex) — needs `.first()`. Neither is fixable from the screen side without changing correct, spec-matching copy.
