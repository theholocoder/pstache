# Report format

````markdown
# Review: <BASE sha>..<HEAD sha>

- Verdict: APPROVE | APPROVE_WITH_RESERVATIONS | REQUEST_CHANGES | INCOMPLETE
- Round: <n>, <first review | re-review of round n-1>
- Range: <n> commits, <n> files, +<added>/-<removed>
- Spec: <issue or path read | none>
- Warning: <only in by-hand mode with uncommitted changes: "Uncommitted changes included; commit them before marking anything done.">

## Blocking findings (BLOCKER, MAJOR)

- [B1][BLOCKER][<axis>] `path:line`: <problem>. Evidence: <quote or command output>. Fix: <concrete change>.
- [M1][MAJOR][<axis>] ...

None: write "None".

## Checks run

| Command | Result |
|---|---|
| `<tests>` | 42 passed, 1 failed (...) |
| `<lint>` | |
| `<typecheck>` | |
| `<feature run or verify-* skill>` | |

Pre-existing failures: <list or none>. Could not run: <which and why>.

## Checklist

### 1. Correctness
- Real input traced end to end: <which, result>
- Findings:

### 2. Spec
| Acceptance criterion (quoted) | Met | Evidence |
|---|---|---|
| "..." | yes / no | <test, output, `path:line`> |

### 3. Tests
### 4. Security
### 5. Error handling and operability
### 6. Standards and conventions
### 7. Docs and migration

## Other findings (MINOR, NIT)

- [m1][MINOR][<axis>] `path:line`: ...
- [n1][NIT][<axis>] ... (5 at most)

## Re-review (round 2 and later)

| Finding | Status | Fix commit | Evidence |
|---|---|---|---|

## Coverage

| File | +/- | Read in full |
|---|---|---|

## Verdict

<verdict>. <One to three sentences citing finding ids.>
````
