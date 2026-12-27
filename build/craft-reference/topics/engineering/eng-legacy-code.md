---
id: eng-legacy-code
summary: Code without tests: characterisation tests, seams, sprout and wrap, old against new, strangler order, when to stop.
reviewed: 2026-12
---
# Legacy code: changing what has no tests

The first aim is to know what the code does today, right or wrong. The change comes after.

## Characterisation tests {#characterisation}

A characterisation test pins present behaviour, not intended behaviour.

1. Call the code with a real input and assert something plainly wrong.
2. Read the actual value from the failure and make it the expected value.
3. Repeat for each branch the change can reach; coverage shows the untouched ones.
4. Break the code on purpose, one line at a time. A line whose break turns no test red is not pinned.

| Awkward output | Pin it by |
|---|---|
| Clock, random values, generated ids | passing them in; else replacing them with fixed marks before comparing |
| Unordered rows or map keys | sorting, when order is no promise to callers |
| Large text, JSON or reports | a stored snapshot, read by a person once before it is trusted |
| Writes and outgoing calls | recording each call and its arguments at the boundary |
| Errors | the type and the message callers depend on |

A bug found here is pinned too, with a name that says so (`keeps_double_rounding_bug`). Someone may rely on it, so its repair is a separate change.

## Finding a seam {#seams}

A seam is a place where behaviour can be swapped without editing the code around it.

| Obstacle | Smallest opening |
|---|---|
| A service built inside a method | a constructor or method parameter whose default is today's object |
| A static or global call | a thin method around it that a test can replace |
| Work done in a constructor | a second entry that takes the finished parts |
| One long function | extract the piece to change, moved unchanged, by the editor's refactoring if there is one |
| No way in at all | test one level out: the command, the HTTP route, the file it writes |

Before tests exist, make only edits of this kind: small, mechanical and each compiled.

## Sprout and wrap {#sprout-wrap}

| Form | Shape | Fits | Cost |
|---|---|---|---|
| Sprout | new logic in a new, tested function, called from one line in the old code | the addition is separate from what surrounds it | the old code stays untested |
| Wrap | the old function renamed; a new one with its name calls it and adds work before or after | something has to happen around every call | one more layer, and a name to choose well |

Both suit a small addition under time pressure. A third sprout in one function says it is time to pin and restructure it.

## Comparing old and new {#comparison}

- Keep the old version callable, and run both on the same inputs.
- Use inputs the author of the new code did not look at: a sample of real data with personal fields replaced, plus generated values. Examples used while writing it prove little.
- Include empty, one, many, the largest seen, malformed, non-ASCII, negative and boundary dates.
- Compare results, errors and side effects. List permitted differences first, each with a reason.
- In production, serve the old answer and record the new one beside it. The shadow run writes nothing and sends nothing.

Then show the comparison can fail. Plant one difference in the new version (a changed rounding, a dropped row, a swapped order) and run it again. It has to report that difference. If it stays quiet, the inputs miss the path or the comparer hides it. Remove the plant and run once more.

Report the number of inputs, how they were chosen, the differences and the planted one that was caught.

## Replacing in slices {#strangler}

1. Put one entry point in front of the old part: a route, a facade or an interface. Nothing else changes.
2. List what crosses it: callers, tables, files, schedules.
3. Move a read-only slice with few callers first, to prove the path. Then the slice that changes most often; the rare and tangled ones last.
4. For each slice: pin, build, compare, send a small share, then all, with a switch back.
5. Give each piece of data one owner at a time. Two writers need a rule for conflicts.
6. Delete the old slice before starting the next. A half-moved system costs more than either whole one.

## When to stop {#stop}

- The code the change touches is pinned and the change is in. Neighbouring mess is a note, not this task.
- Code nobody calls: show that with logs or usage counts, then propose its removal.
- Stable code that is ugly, correct and rarely edited: leave it.
- Pinning costs more than the change risks: make the smallest edit, say what is untested, and name the manual check.
- The behaviour is unclear and callers disagree: that is a product question, not a test.
