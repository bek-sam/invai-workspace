---
name: scale-rerun-t56-5
description: Scale re-run traps - press queue exhausted by one accepted-path storm; kill chains by ps eww, never newline PID lists
metadata:
  type: project
---
One accepted-path 10-min storm drains the large profile's press queue (about 639 waiting units), so a second run's setup throws "no scan targets"; use SCAN_PATH=blocked for follow-up runs (the bucket admits before the handler). Stop scratch stacks with `ps eww -ax | grep <tag> | awk '{print $1}' | xargs kill` (a `$(...)` list with newlines runs the extra PIDs as commands); drop the DB only after pg_terminate_backend of leftover sessions.
