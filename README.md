# simple-flask-db

Example to demonstrate the creation of a basic database API using Flask in Python. Handles the creation of a new database and insertion of a handful of records to the database, as well as establishes basic functionality for a RESTful API. Uses Pytest for unit testing via tests/test_app.py, which can be run via `pytest tests/test_app.py -v` in the terminal.

## Requirements

- Python
- Flask
- Pytest

## Installation

```bash
# Clone the repository
git clone https://github.com/westonmurdock23/simple-flask-db
cd simple-flask-db

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest tests/test_app.py -v
```
