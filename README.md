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

Open <http://127.0.0.1:8080> and enter your name, last name, and birth date.
Your age is calculated automatically and included when you choose Say hello.
Say goodbye does not require a birth date. Use Close to dismiss the pop-up. Stop the server with
Ctrl+C. On macOS or Linux, activate the environment with
`source .venv/bin/activate` instead.