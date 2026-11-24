# Attempt5 Evidence Contract V4 build validation

- Attempt3 and Attempt4 evidence inspected from user Library ZIPs; all mutable runtime log files checked by required markers rather than raw SHA.
- Attempt4 stdout/stderr/live logs and launch JSON semantic fields validated against original evidence.
- Attempt3 stdout/stderr/live logs and launch JSON semantic fields validated against original evidence.
- Exact SHA retained for Attempt4 receipt/report/project closure, Attempt4 install receipt, Attempt3 receipt/source PNG, prep receipt/report/closure, auths and all frozen source files.
- Unit tests cover that runtime filenames never occur in raw SHA dictionaries and both historic evidence sets satisfy marker contracts.
- Policy V4 and Manifest V4 remain exact, unchanged.
- Installation read-only audit runs before package copy; tests drain stdout/stderr concurrently and time out at 120 seconds.
- No Godot, media, or Smoke18 execution during build.
