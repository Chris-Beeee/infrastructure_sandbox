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
    # 1. Check if you have set an environment variable locally
    custom_target = os.environ.get("MY_TEST_TARGET_DIR")

    if custom_target:
        # 2. Use your local, secret path
        return {
            custom_target: [
                "intro.txt",
                "para_1.txt"
            ]
        }
    else:
        # 3. Fallback to the default repository logic for GitHub / CI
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
