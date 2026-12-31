#!/usr/bin/env bash
#
# Creates the six exercise issues on GitHub.
#
# This is a MAINTAINER tool, not part of the exercises. Run it once after
# adding your collaborator, so there is real work waiting for them in the
# Issues tab.
#
#   bash scripts/seed-issues.sh              # create the issues
#   ASSIGNEE=their-github-username bash scripts/seed-issues.sh
#
# Requires the GitHub CLI, authenticated:  gh auth status
#
# NOTE: running this twice creates duplicates. It does not check for
# existing issues.

set -euo pipefail

ASSIGNEE="${ASSIGNEE:-}"

assign_args=()
if [[ -n "$ASSIGNEE" ]]; then
  assign_args=(--assignee "$ASSIGNEE")
fi

new_issue() {
  local title="$1" labels="$2" body="$3"
  echo "Creating: $title"
  gh issue create \
    --title "$title" \
    --label "$labels" \
    "${assign_args[@]}" \
    --body "$body"
}

# ---------------------------------------------------------------------------

new_issue \
  "average_score() reports averages that are too low" \
  "bug,good first issue" \
  'Reported by a user of the gradebook.

Four scores of 90, 80, 100 and 70 should average to **85.0**. The function
returns **62.5** instead. A single score of 42 returns **0.0**, which is
clearly wrong.

`highest_score()` in the same file appears to be fine.

**Where:** `exercises/01_off_by_one/scores.py`

### Acceptance criteria
- [ ] All three tests in `test_scores.py` pass
- [ ] You found the cause with a **breakpoint**, not by reading the code
- [ ] The PR description says which variable gave it away

See `exercises/01_off_by_one/README.md` for a walkthrough of the debugger.'

new_issue \
  "Every category contains every product" \
  "bug,good first issue" \
  'Running `python exercises/02_wrong_state/inventory.py` produces buckets that
each contain all five products:

```
{"food": ["hammer", "apple", "wrench", "bread", "notebook"],
 "office": ["hammer", "apple", "wrench", "bread", "notebook"],
 "tools": ["hammer", "apple", "wrench", "bread", "notebook"]}
```

The keys are correct. The values are not.

**Where:** `exercises/02_wrong_state/inventory.py`

### Acceptance criteria
- [ ] `test_tools_bucket` and `test_office_bucket_has_one_item` pass
- [ ] You watched the bug happen by stepping through the loop with `F10`
- [ ] The PR explains *why* one `append` affected three keys'

new_issue \
  "Sales report crashes, and the error does not say which row is bad" \
  "bug" \
  'The report dies on import of the data:

```
ValueError: too many values to unpack (expected 4)
```

There are only six rows here so it is survivable, but the real file has
thousands and this error would be useless. Two things to fix.

**Where:** `exercises/03_exception/sales_report.py`

### Acceptance criteria
- [ ] The malformed row is corrected so `test_total_revenue_of_the_whole_file` passes
- [ ] `parse_row()` raises an error that **names the offending row** when a row
      does not have exactly 4 fields
- [ ] The PR says how you found which row it was

The second point matters more than the first. A good error message saves the
next person from opening a debugger at all.'

new_issue \
  "truncate() has no test coverage" \
  "enhancement" \
  'The function works for the two cases in its docstring, and is completely
untested otherwise. Before we rely on it anywhere, it needs tests.

**Where:** `exercises/04_write_the_test/`

### Acceptance criteria
- [ ] A test for each case in the checklist in that folder'"'"'s README
- [ ] Each test checks **one** thing and is named after the behaviour
- [ ] Any bug the new tests uncover is fixed in the same PR
- [ ] The PR describes anything surprising you found

Write the tests before you look for bugs. The point of the exercise is that
listing the cases is what finds them.'

new_issue \
  "Implement initials()" \
  "enhancement" \
  'We need a helper that turns a name into dotted initials, e.g.
`"Ada Lovelace"` -> `"A.L."`.

The test suite is already written and describes every case the function has to
handle. The function itself is a stub that raises `NotImplementedError`.

**Where:** `exercises/05_red_green/initials.py`

### Acceptance criteria
- [ ] All eleven cases in `test_initials.py` pass
- [ ] `test_initials.py` is **not modified** — the tests are the specification
- [ ] Once green, the function is tidied up, and the tests still pass

Read the tests first. They tell you more about what to build than this issue
does.'

new_issue \
  "Practice: cause and resolve a merge conflict" \
  "documentation" \
  'Not a real bug. This one is a drill.

Work through `exercises/06_merge_conflict/README.md`, which walks you through
deliberately creating a conflict on throwaway branches and resolving it.

### Acceptance criteria
- [ ] You opened a PR for the "add tea to the list" change and waited for review
- [ ] You caused a conflict on purpose and resolved it
- [ ] You ran `git merge --abort` at least once to see that it is safe
- [ ] The practice branches are deleted afterwards

Nothing in this one should touch `main` except through a reviewed PR.

Close this issue yourself when done, with a comment about which part was most
confusing — that tells me what to explain better.'

echo
echo "Done. Review them at: $(gh repo view --json url -q .url)/issues"
