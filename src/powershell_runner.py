import os
import subprocess
import json
import logging

# Configure basic logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

# Base directory for PowerShell scripts
POWERSHELL_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "powershell"))

def to_powershell_value(val):
    """Converts a Python value to its PowerShell literal equivalent."""
    if val is True:
        return "$true"
    elif val is False:
        return "$false"
    elif val is None:
        return "$null"
    elif isinstance(val, (int, float)):
        return str(val)
    elif isinstance(val, str):
        # Escape single quotes by doubling them
        escaped = val.replace("'", "''")
        return f"'{escaped}'"
    elif isinstance(val, (list, tuple)):
        elements = ", ".join(to_powershell_value(x) for x in val)
        return f"@({elements})"
    elif isinstance(val, dict):
        elements = "; ".join(f"{to_powershell_value(k)}={to_powershell_value(v)}" for k, v in val.items())
        return f"@{{{elements}}}"
    else:
        # Fallback to string representation
        escaped = str(val).replace("'", "''")
        return f"'{escaped}'"

def run_powershell_script(script_name: str, params: dict = None) -> list | dict:
    """
    Executes a PowerShell script from the 'powershell' folder with parameters.
    Returns the parsed JSON output from the script.
    """
    script_path = os.path.join(POWERSHELL_DIR, script_name)
    if not os.path.isfile(script_path):
        raise FileNotFoundError(f"PowerShell script not found: {script_path}")

    # Build the PowerShell command string
    cmd_parts = [f"& '{script_path}'"]
    if params:
        for key, val in params.items():
            # If it's a switch parameter and True, just add the switch name
            if isinstance(val, bool) and val is True:
                cmd_parts.append(f"-{key}")
            elif isinstance(val, bool) and val is False:
                # Omit switch parameters that are False
                continue
            else:
                cmd_parts.append(f"-{key} {to_powershell_value(val)}")

    full_command = " ".join(cmd_parts)
    
    # We wrap the command to execute powershell with appropriate settings
    args = [
        "powershell.exe",
        "-NoProfile",
        "-NonInteractive",
        "-ExecutionPolicy", "Bypass",
        "-Command", full_command
    ]

    logger.debug(f"Running PowerShell command: {full_command}")
    
    process = subprocess.run(
        args,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
    )

    if process.returncode != 0:
        error_msg = process.stderr.strip() or f"Process exited with code {process.returncode}"
        logger.error(f"PowerShell Execution Error: {error_msg}")
        raise subprocess.SubprocessError(f"PowerShell script failed:\n{error_msg}\nStdout:\n{process.stdout}")

    stdout_str = process.stdout.strip()
    if not stdout_str:
        return []

    try:
        data = json.loads(stdout_str)
        # Check if the returned object represents a structured PowerShell error
        if isinstance(data, dict) and "Error" in data:
            raise RuntimeError(f"PowerShell Logic Error: {data.get('Message', data['Error'])}")
        return data
    except json.JSONDecodeError as e:
        logger.warning(f"Could not parse PowerShell output as JSON. Raw output:\n{stdout_str}")
        return stdout_str
