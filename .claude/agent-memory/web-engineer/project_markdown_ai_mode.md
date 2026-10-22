---
name: markdown-ai-mode
description: Assistant answers use parseMarkdown({source:"ai"}) + MarkdownBlocks compact; test and build quirks
metadata:
  type: project
---
Assistant answers render via `src/components/assistant-answer.tsx` (AI mode: no images, only in-app `/` links, no frontmatter). `pnpm build` fails unless `VITE_API_URL=` is set (even empty). The repo has no jsdom or testing-library; component tests call `renderToStaticMarkup(createElement(C, props))`. pkill is blocked by the guard hook: kill by PID or `lsof -tiTCP:<port>`. The guard also rejects some heredocs with prose lines; use the Write tool for files.
