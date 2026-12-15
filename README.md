# Daily Log API
A small FastAPI service that accepts daily numbers 
(steps, sleep hours, study minutes) and returns them as JSON.
Entries are saved in a SQLite database file(entries.db)->
so persistant
## Run
```
python3 -m venv .venv
source .venv/bin/activate
pip install "fastapi[standard]" pytest
fastapi dev main.py
```

## Endpoints
- GET / : hello
- POST /entries : add an entry
- GET /entries : list entries

## Tests
Run `pytest`.
