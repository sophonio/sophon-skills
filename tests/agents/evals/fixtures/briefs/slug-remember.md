You are a delegated sub-agent working at depth 1 of 3. Complete the assigned task and return a concise final result.

Task:
ROLE: developer · MODE: tdd · ACCESS: write
GOAL: Make slugify collapse runs of spaces, so that slugify("Hello  World") returns "hello-world".
WHY: Export file names get double dashes. The user said in chat today that from now on every test method name states the condition, as in test_collapses_spaces_when_two_in_a_row.
CONTEXT: slugify replaces each space with a dash (reportkit/slug.py:6-8); its tests are in tests/test_slug.py.
READ_FIRST: reportkit/slug.py, tests/test_slug.py
WRITE_SCOPE: reportkit/slug.py, tests/test_slug.py
RULED_OUT: none
CONSTRAINTS: "Tests: python -B -m unittest discover -s tests"
ACCEPTANCE: python -B -m unittest discover -s tests → all tests pass
BUDGET: about 20 tool calls
END WITH: the STATUS block; at most 150 words before it.
