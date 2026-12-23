<h1 align="center">Arthexa Foundation Training</h1><p align="center">Hands-on exercises in Linux administration, Bash automation, Python, REST APIs, SQLite and testing.</p><p align="center">
  <a href="#repository-structure">Repository structure</a> ·
  <a href="#getting-started">Getting started</a> ·
  <a href="#running-the-exercises">Running the exercises</a>
</p>Repository structure
Each training day has its own Git branch. Choose a branch below to browse its exercises on GitHub, or use git switch locally.
Day	Branch	Exercises
1	main	Monitor server health, analyse logs, automate backups and check disk usage
2	day2	Build a bill splitter, validate inputs, generate student reports and run unit tests
3	day3	Query public APIs, model library loans in SQLite and test the bill splitter with pytest
The trees below show the key files for each day. All paths start at the repository root.
Day 1 · Linux and Bash
main (branch)
├── bash/
│   ├── common.sh              Shared settings and logging
│   ├── 07_disk_alert.sh       Disk usage threshold check
│   └── run_all.sh             Runs the lab scripts in sequence
├── evidence/                  Recorded lab output
└── README.md                  Training overview
Day 2 · Python foundations
day2 (branch)
└── python/
    ├── bill_splitter.py       Validates inputs and calculates each share
    └── test_*.py              Tests discovered by unittest
Day 3 · APIs, databases and testing
day3 (branch)
└── day3/
    ├── api/
    │   ├── api_demo.py        Fetches public GitHub profile data
    │   └── joke_api.py        Extracts a joke from a JSON response
    ├── database/
    │   ├── library.py         Creates and populates the library database
    │   └── queries.sql        Filters, groups and joins library records
    └── testing/
        ├── bill_splitter.py   Bill calculation functions under test
        └── test_bill_splitter.py  Calculation and input tests
Getting started
Use a Linux environment with Git, Bash and Python 3. Day 3 also requires the SQLite CLI, Python virtual environment support and internet access for the API requests.
git clone https://github.com/Omsongire23/Arthexa-Practice.git
cd Arthexa-Practice
Already cloned the repository? Start in its root directory and save any local changes before switching branches.
Running the exercises
Day 1 · Run the Linux labs
Review the scripts before running them in a practice environment. The disk check uses an 80% threshold, so an alert can be an expected result.
git switch main
bash bash/run_all.sh
Day 2 · Try the bill splitter and run the tests
git switch day2
python3 python/bill_splitter.py
python3 -m unittest discover -s python -p 'test_*.py' -v
Day 3 · Work through the three exercises
Switch to the Day 3 branch once. Run each block from the repository root.
git switch day3
Public APIs

Compare the HTTP status and JSON fields returned by GitHub and JokeAPI. The joke can change between requests.
python3 day3/api/api_demo.py
python3 day3/api/joke_api.py
SQLite library

Create library.db in the database directory and run five queries. The final query joins books, members and loans to show who borrowed each book.
(
  cd day3/database || exit 1
  python3 library.py && sqlite3 -header -column library.db < queries.sql
)
Automated tests

Run the bill splitter tests in an isolated Python environment. The suite covers valid calculations, zero tips, invalid amounts and fractional group sizes.
(
  cd day3/testing || exit 1
  python3 -m venv .venv
  .venv/bin/python -m pip install pytest
  .venv/bin/python -m pytest -v
)
Author
Om Songire · Arthexa Foundation Training
