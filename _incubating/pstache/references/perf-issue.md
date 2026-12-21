# Perf issue

**You own the measurement story.** Tie every fix to a measurement. Don't read source instead of measuring.

1. **Baseline.** Capture a trace or benchmark on the real surface. Vet it (explain-the-number): what limits it, how many runs, what spread.
2. **Hypothesize from the trace**, not from the code alone. Try the cheapest fixes first, and stop when one meets the target:
   1. Don't do it: stop work whose result nothing uses.
   2. Do it, but not again: cache.
   3. Do it less.
   4. Do it later.
   5. Do it when no one is waiting.
   6. Do it concurrently.
   7. Do it cheaper.
3. **Fix one thing at a time**: a `pstache:implementer` subagent makes each attempt and commits it, and you measure after each attempt (sequence-verifiable-units). Revert what didn't help.
4. **Compare** baseline and after with the same method and run count. "Inconclusive" is not a pass.
5. Cite the numbers in the PR. Run **Opening a PR**.

**Reply:** baseline, after, delta, run count, and where the raw measurements are.
