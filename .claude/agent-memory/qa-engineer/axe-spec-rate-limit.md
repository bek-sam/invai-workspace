---
name: axe-spec-rate-limit
description: Sign-in is 20/min per IP in Valkey and the dev .env has a real OpenAI key; both bite e2e runs
metadata:
  type: project
---
2026-10-10 T-32-3: an e2e spec that signs in many times (6 in the first axe draft) trips the 20/min sign-in limit (429 "Too many tries" at the next spec's login); sign in once per role and reuse storageState. The counter lives in Valkey, so an API restart does not clear it.
Start dev:all for e2e with the OpenAI and Anthropic key variables set to empty (see the runbook): invai-backend/.env holds a real OpenAI key, which makes golden step 11 return model text ("Only 10 of 13 tags used") and spends money. dev:all ignores SIGINT when backgrounded: kill the PID and its descendants with SIGTERM.
