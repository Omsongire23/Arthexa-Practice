<h1 align="center">Arthexa Foundation Training</h1>

<p align="center">
  Practical implementations of Linux Administration, Bash Automation,
  Python Programming, REST APIs, Databases and Software Testing.
</p>

<p align="center">
  <a href="#overview">Overview</a> •
  <a href="#repository-structure">Repository Structure</a> •
  <a href="#technologies-used">Technologies</a> •
  <a href="#getting-started">Getting Started</a> •
  <a href="#execution">Execution</a> •
  <a href="#learning-outcomes">Learning Outcomes</a>
</p>

---

## Overview

This repository documents my practical learning and assignments
completed as part of the Arthexa Foundation Training program.

The training focuses on developing software engineering fundamentals
through hands-on implementation, problem-solving, debugging,
automation and version control.

Each training day is maintained on a dedicated Git branch to keep
assignments organised and track learning progress.

## Repository Structure

| Day | Branch | Focus Area |
|:---:|:------:|------------|
| 01 | [`main`](https://github.com/Omsongire23/Arthexa-Practice/tree/main) | Linux Administration and Bash Automation |
| 02 | [`day2`](https://github.com/Omsongire23/Arthexa-Practice/tree/day2) | Python Programming and Problem Solving |
| 03 | [`day3`](https://github.com/Omsongire23/Arthexa-Practice/tree/day3) | REST APIs, Databases and Software Testing |

### Day 01 — Linux and Bash

**Branch:** `main`

```text
Arthexa-Practice/
│
├── bash/
│   ├── common.sh              # Shared functions and configuration
│   ├── 07_disk_alert.sh       # Disk usage monitoring
│   └── run_all.sh             # Execute practical scripts
│
├── evidence/                  # Execution evidence
│
└── README.md                  # Repository documentation
```

<details>
<summary><b>Topics Covered</b></summary>

- Linux commands and file permissions
- Application log analysis
- Server health monitoring
- Backup and recovery
- Process management
- HTTP service testing
- Disk usage monitoring and alerts
- Incident reporting
- Bash scripting and automation

</details>

### Day 02 — Python Foundations

**Branch:** `day2`

```text
Arthexa-Practice/
│
├── python/
│   ├── bill_splitter.py       # Bill calculation and validation
│   └── test_*.py              # Automated unit tests
│
└── README.md                  # Documentation
```

<details>
<summary><b>Topics Covered</b></summary>

- Computational thinking
- Algorithms and problem-solving
- Functions and modular programming
- Bill splitter implementation
- Input validation and exception handling
- Data modelling and abstraction
- Time complexity analysis
- Student marks report
- Debugging and unit testing

</details>

### Day 03 — Software Engineering Fundamentals

**Branch:** `day3`

```text
Arthexa-Practice/
│
├── day3/
│   │
│   ├── api/
│   │   ├── api_demo.py           # GitHub REST API integration
│   │   ├── joke_api.py           # External public API integration
│   │   ├── github_user.json      # Successful API response
│   │   ├── github_error.json     # Error response
│   │   └── README.md             # API documentation
│   │
│   ├── database/
│   │   ├── library.py            # SQLite database implementation
│   │   ├── queries.sql           # SQL queries and JOIN operations
│   │   ├── .gitignore            # Generated database exclusions
│   │   └── README.md             # Database documentation
│   │
│   └── testing/
│       ├── bill_splitter.py      # Application under test
│       ├── test_bill_splitter.py # Automated test cases
│       ├── code_review.md        # Code review notes
│       ├── .gitignore            # Environment and cache exclusions
│       └── README.md             # Testing documentation
│
└── README.md                     # Repository documentation
```

<details>
<summary><b>Topics Covered</b></summary>

#### REST APIs and HTTP

- Client-server communication
- HTTP request and response lifecycle
- GitHub REST API integration
- Public API integration
- JSON parsing and data extraction
- HTTP status codes
- Exception handling and troubleshooting

#### Databases and SQL

- Relational database design
- SQLite database connectivity
- Primary and foreign keys
- Parameterized queries
- SQL filtering and sorting
- Aggregate functions and GROUP BY
- INNER JOIN operations
- Referential integrity

#### Software Testing

- Automated unit testing using Pytest
- Positive and negative testing
- Boundary value testing
- Exception handling validation
- Intentional bug introduction
- Root cause analysis
- Regression testing
- Code review fundamentals

</details>

---

## Technologies Used

| Category | Technologies |
|----------|--------------|
| Operating System | Ubuntu Linux |
| Programming Languages | Python, Bash |
| Database | SQLite |
| Query Language | SQL |
| API Testing | Postman, curl |
| Testing Frameworks | Pytest, unittest |
| Version Control | Git, GitHub |
| Development Tools | VS Code, Nano, Terminal |
| Data Formats | JSON, Markdown |
| Connectivity | HTTP, HTTPS, SSH |

---

## Getting Started

### Prerequisites

Ensure the following tools are installed on your system.

- Ubuntu Linux or a compatible Linux distribution
- Python 3
- Git
- SQLite3
- curl
- pip
- Python virtual environment support

### Installation

```bash
sudo apt update

sudo apt install git python3 python3-pip python3-venv sqlite3 curl -y
```

### Clone the Repository

```bash
git clone https://github.com/Omsongire23/Arthexa-Practice.git
```

```bash
cd Arthexa-Practice
```

### View Available Branches

```bash
git branch -a
```

---

## Execution

Run each section from the repository root.
Save any local changes before switching branches.

### Linux and Bash Practicals

```bash
git switch main

bash bash/run_all.sh
```

Review the scripts before execution and use a practice environment.

### Python Practicals

```bash
git switch day2
```

Run the bill splitter application.

```bash
python3 python/bill_splitter.py
```

Execute automated unit tests.

```bash
python3 -m unittest discover -s python -p 'test_*.py' -v
```

### REST API Integration

```bash
git switch day3
```

Run the GitHub API integration.

```bash
python3 day3/api/api_demo.py
```

Run the external public API integration.

```bash
python3 day3/api/joke_api.py
```

An active internet connection is required for API requests.

### SQLite Database

```bash
git switch day3

cd day3/database

python3 library.py
```

Execute SQL queries.

```bash
sqlite3 -header -column library.db < queries.sql
```

Verify database integrity.

```bash
sqlite3 library.db "PRAGMA integrity_check;"
```

Return to the repository root.

```bash
cd ../..
```

### Automated Testing

```bash
git switch day3

cd day3/testing
```

Create and activate a virtual environment.

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Install dependencies.

```bash
python -m pip install pytest
```

Execute the complete test suite.

```bash
python -m pytest -v
```

Rerun previously failed tests.

```bash
python -m pytest --lf -v
```

Deactivate the virtual environment.

```bash
deactivate

cd ../..
```

---

## Testing and Validation

The bill splitter test suite covers normal calculations,
boundary conditions and invalid inputs.

| No. | Test Scenario | Expected Behaviour |
|:---:|---------------|--------------------|
| 01 | Normal bill calculation | Correct total |
| 02 | Zero tip | Original bill amount |
| 03 | Single person | Full bill amount with tip |
| 04 | Multiple people | Equal distribution |
| 05 | Zero people | ValueError |
| 06 | Negative bill | ValueError |
| 07 | Negative tip | ValueError |
| 08 | Tip exceeding 100% | ValueError |
| 09 | Invalid text input | ValueError |
| 10 | Fractional number of people | ValueError |

---

## Learning Outcomes

Through these practical assignments, I developed experience in:

- Managing Linux systems through the command line.
- Automating repetitive tasks using Bash scripts.
- Writing modular and reusable Python programs.
- Implementing input validation and exception handling.
- Integrating external REST APIs.
- Processing structured JSON responses.
- Designing relational databases.
- Writing SQL queries and joining related tables.
- Developing automated unit tests.
- Identifying and resolving software defects.
- Managing source code using Git branches.
- Maintaining technical documentation.

---

## Author

**Om Songire**

Arthexa Foundation Training

[GitHub Profile](https://github.com/Omsongire23) ·
[Repository](https://github.com/Omsongire23/Arthexa-Practice) ·
[Branches](https://github.com/Omsongire23/Arthexa-Practice/branches)

---

<p align="center">
  <a href="#arthexa-foundation-training">Back to top</a>
</p>
