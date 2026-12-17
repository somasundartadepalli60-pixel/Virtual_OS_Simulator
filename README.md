# Virtual OS Simulator
Local educational simulator. Python 3.10+ standard library, HTML, CSS, JS and SQLite. No external packages or APIs.

Run `python app.py` and open http://127.0.0.1:8000. Edit the example JSON or reset it, run simulations, compare algorithms, inspect results and export JSON. History is isolated by browser session cookie. This is a local-only tool, not an authenticated multi-user production service.

Algorithms: FCFS, SJF, priority (lower number first), RR, SRTF; FIFO/LRU/optimal paging; Banker safety check; wait-for graph cycle membership. Unsafe Banker states do not necessarily mean an existing deadlock. Simulated time is discrete and excludes context-switch costs.

Run `python -m unittest discover -s tests`. Generated benchmark tests are explicitly separated from application code; physical LOC includes those tests. Browser rendering is not independently verified.
