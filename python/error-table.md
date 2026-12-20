# Edge cases
| Input | Naive risk | Expected |
|---|---|---|
| People 0 | Divide by zero | Reject |
| People -2 | Negative answer | Reject |
| People 2.5 | Fractional people | Reject |
| Bill -1 | Negative charge | Reject |
| Tip 500 | Excessive tip | Reject |
| Tip -5 | Hidden discount | Reject |
| Bill abc | Conversion error | Reject cleanly |
| Bill empty | Conversion error | Reject cleanly |
| Bill NaN / Infinity | Nonfinite total | Reject |
| Bill 0 | Zero amount | Accept |
| One person | Full total | Accept |
Run test_day2.py and record your actual results.
