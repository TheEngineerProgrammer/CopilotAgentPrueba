# NiceGUI sample

A small Python website with a personalized greeting.

## Run locally

Create and activate a virtual environment, then install the dependency:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

Open <http://127.0.0.1:8080>, enter your name and last name, and choose a greeting to
show it in a pop-up. Use Close to dismiss it. Stop the server with
Ctrl+C. On macOS or Linux, activate the environment with
`source .venv/bin/activate` instead.