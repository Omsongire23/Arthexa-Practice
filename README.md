# Arthexa Foundation Training

This repository collects my Arthexa Foundation Training exercises in Linux administration, Bash automation, Python, REST APIs, SQL and automated testing.

## Repository Structure

| Branch | Description |
|--------|-------------|
| [`main`](https://github.com/Omsongire23/Arthexa-Practice/tree/main) | Linux administration and Bash scripting |
| [`day2`](https://github.com/Omsongire23/Arthexa-Practice/tree/day2) | Python foundation assignments |
| [`day3`](https://github.com/Omsongire23/Arthexa-Practice/tree/day3) | REST APIs, SQLite and automated testing |

## Day 1 – Linux and Bash

- Linux commands and file permissions
- Application log analysis
- Server health monitoring
- Backup and recovery
- Process management
- HTTP service testing
- Disk usage alerts
- Incident reporting and automation

## Day 2 – Python

- Computational thinking and algorithms
- Bill splitter and input validation
- Data modelling and abstraction
- Time complexity analysis
- Student marks report
- Debugging and unit testing

## Day 3 – APIs, databases and testing

- [REST APIs](https://github.com/Omsongire23/Arthexa-Practice/tree/day3/day3/api) — Fetch GitHub profile data and programming jokes, parse JSON and handle HTTP errors.
- [SQLite library](https://github.com/Omsongire23/Arthexa-Practice/tree/day3/day3/database) — Create books, members and loans tables. Filter and group books, then join all three tables to show who borrowed each book.
- [Bill splitter tests](https://github.com/Omsongire23/Arthexa-Practice/tree/day3/day3/testing) — Use 10 pytest cases to check tip calculations, bill splitting and invalid inputs.

## Technologies Used

Ubuntu Linux · Bash · Python · Git · GitHub · SSH · VS Code · curl · Postman · SQLite · pytest

## Execution

Start each section from the repository root. Save local changes before switching branches.

### Linux and Bash Practicals

```bash
git switch main
chmod +x bash/*.sh
bash bash/run_all.sh
```

### Day 2 Python Practicals

```bash
git switch day2
python3 -m unittest discover -s python -p 'test_*.py' -v
```

### Day 3 practicals

The API scripts need internet access. The database exercise uses the SQLite command-line tool. The tests use pytest in a Python virtual environment.

```bash
git switch day3
python3 day3/api/api_demo.py
python3 day3/api/joke_api.py

# Create library.db and run all five queries in the same directory
(
  cd day3/database || exit 1
  python3 library.py
  sqlite3 -header -column library.db < queries.sql
)

# Run the bill splitter tests
(
  cd day3/testing || exit 1
  python3 -m venv .venv
  .venv/bin/python -m pip install pytest
  .venv/bin/python -m pytest -v
)
```

Practical execution evidence is maintained in the `evidence/` directory.

## Author

**Om Songire**

Arthexa Foundation Training
