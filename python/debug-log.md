# Debugging
1. Missing colon in function declaration causes SyntaxError; add colon.
2. total = m overwrites accumulated marks: average becomes 30.0; replace with total += m.
3. max(mark) refers to undefined variable, causing NameError; use max(marks).
Expected final output: average 80.0, highest 90. Reproduce each change in a separate disposable copy.
