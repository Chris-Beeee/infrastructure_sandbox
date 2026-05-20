import pytest
import os

@pytest.fixture
def target_services():
    """
    Returns a list of Windows services to check.
    Customize this list as needed for your target machines.
    """
    return [
        "WinRM",       # Windows Remote Management (critical for orchestration)
        "wuauserv",    # Windows Update service
        "Spooler",     # Print Spooler
        "EventLog"     # Windows Event Log
    ]

@pytest.fixture
def folder_checks():
    """
    Returns a dictionary of folder paths and the files expected to be in them.
    Each key is a absolute path (or relative to workspace), and the value is a list of expected filenames.
    
    By default, we test the root of this repository to verify the framework works out-of-the-box!
    """
    workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    
    return {
        workspace_root: [
            "requirements.txt",
            "pyproject.toml",
            "run.ps1"
        ],
        os.path.join(workspace_root, "src"): [
            "__init__.py",
            "powershell_runner.py",
            "utils.py"
        ]
    }
