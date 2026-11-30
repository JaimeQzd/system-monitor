# System Monitor

A lightweight local resource monitoring dashboard built with Python, Streamlit and psutil.

## Screenshot

![System Monitor Dashboard](system-monitor-preview.png)

## Features

- Live CPU, RAM and disk usage
- Configurable warning thresholds and refresh interval
- Rolling CPU and RAM history (60 samples)
- Basic system information

## Getting started (Windows PowerShell)

Requires Python 3.12 or a compatible version.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit. Stop with Ctrl+C.

## Tests

```powershell
python -m unittest discover -s tests
```

## How it works

psutil reads operating system metrics; Streamlit renders them and periodically refreshes the dashboard. The history is stored in memory per browser session. `monitor.py` contains the independently testable alert rule.

## Limitations

This is a local monitoring tool, not a distributed infrastructure monitoring service. It does not persist metrics or send notifications. Disk usage refers to the drive containing the user's home directory.
