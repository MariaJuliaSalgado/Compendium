
import sys
import subprocess
from pathlib import Path

def start_server(port=8501):

    # Locate the project's root directory
    root = Path(__file__).resolve().parent.parent

    # Locate the main application
    app_path = root / "app.py"

    # Start the Streamlit server as a separate process
    process = subprocess.Popen([
        sys.executable,             # Current Python environment
        "-m",                       # Execute a Python module
        "streamlit",                # Module to execute
        "run",                      # Start the application
        str(app_path),              # Application path
        f"--server.port={port}",    # Server port
        "--server.headless=true"    # Disable automatic browser opening
    ])

    # Return the process so it can be stopped later
    return process


def stop_server(process):

    # Check whether the server is still running
    if process.poll() is None:

        # Terminate the server
        process.terminate()

        # Wait until the server has stopped
        process.wait()
