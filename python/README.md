# Day 2 — Arthexa Foundation Guide
Independent practice examples for guide topics 4–11. Run from the project root. For every exercise, explain inputs, outputs, decisions, loops, data structures, and edge cases to your mentor.

| Guide topic | File | Practice |
|---|---|---|
| 4 Computational thinking | ct-note.md | Chai decomposition / patterns / abstraction / algorithm |
| 5 Logical thinking | algorithms.md, algorithms.py | ATM and second largest, dry runs |
| 6 Problem solving | bill_splitter.py, problem-definition.md | Equal bill splitting |
| 7 Abstraction | models.py, model-notes.md | Ticket / cricket / route map |
| 8 Edge cases | error-table.md, bill_splitter.py | Validation |
| 9 Efficiency | duplicates.py | Time O(n²) vs O(n) |
| 10 Python basics | marks_report.py | Grades, average, highest |
| 11 Debugging | buggy.py, debug-log.md | Three fixes |
| Extension | test_day2.py | Automated checks |

```bash
python3 python/algorithms.py
printf '1200\n10\n4\n' | python3 python/bill_splitter.py
python3 python/models.py
python3 python/duplicates.py
python3 python/marks_report.py
python3 python/marks_report.py --interactive
python3 python/buggy.py
python3 -m unittest discover -s python -p 'test_*.py' -v
```

Expected: bill share 330.00, report average 69.75 and highest Maths, debug average 80.0 and highest 90. Benchmark timings depend on your hardware. Record them yourself.
