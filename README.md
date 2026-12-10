# Parcel Management System

A Python-based command-line application for managing parcel bookings, calculating delivery charges, exporting booking reports, and finding the shortest routes between towns.

## 1. Requirements

- Python 3.10 or later
- pytest (for running tests)

## 2. Project Setup

Clone the repository and open the project folder.

Install the required dependency:

```bash
pip install -r requirements.txt
```

## 3. Running the Application

Run all commands from the project root directory.

### Available Commands

| Command | Description | Exit Codes |
|---|---|---|
| `python vps.py summary data/bookings.csv` | Displays valid bookings, rejected rows, total charges, and service counts. | `0` – Success, `1` – File error |
| `python vps.py export data/bookings.csv out/report.json` | Exports valid bookings and rejected-row details into a JSON file. | `0` – Success, `1` – File error |
| `python vps.py route Tiruchirappalli Madurai` | Finds the shortest route between two towns or reports when no route exists. | `0` – Route found/no route, `1` – File or unknown-town error |

### Example Commands

**Display booking summary:**

```bash
python vps.py summary data/bookings.csv
```

**Export booking report:**

```bash
python vps.py export data/bookings.csv out/report.json
```

**Find the shortest route:**

```bash
python vps.py route Tiruchirappalli Madurai
```

**Check when no route exists:**

```bash
python vps.py route Tiruchirappalli Rameswaram
```

**Handle an unknown town:**

```bash
python vps.py route Trichy Madurai
```

### Optional Roads File

A different roads CSV file can be provided using the `--roads` option.

```bash
python vps.py route Tiruchirappalli Madurai --roads data/roads.csv
```

## 4. Running Tests

Run the test suite from the project root directory:

```bash
python -m pytest -v
```

The tests cover algorithms, parcel models, booking operations, billing calculations, error handling, and CLI functionality.

## 5. Project Structure

```text
.
|-- algorithms.py
|-- COMPLEXITY.md
|-- bench.py
|-- models.py
|-- vps.py
|-- billing.py
|-- BUGS.md
|-- data/
|   |-- roads.csv
|   |-- bookings.csv
|-- tests/
|   |-- test_vps.py
|-- .github/
|   |-- workflows/
|       |-- tests.yml
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## 6. Technologies Used

- Python
- Object-Oriented Programming (OOP)
- CSV file handling
- JSON
- Argparse
- Dijkstra's shortest-path algorithm
- pytest
- Git and GitHub
- GitHub Actions for automated testing