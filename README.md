# Loader practice: rides

Needs Python 3.12 (the course pins 3.12; see `.python-version`). Everything runs on your laptop; no internet API or key is needed.

```bash
python3.12 -m venv .venv          # Windows: py -3.12 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

- `api_server.py`: the practice source. Start it in Terminal 1 when you want a real run.
- `load_rides.py`: the loader you change.
- `fixtures/`: one good file and one file with a broken header.
- `check_fixtures.py`: runs your loader on both fixtures with the network switched off. Do not edit it.
- `warehouse/`: the file the loader appends to.
