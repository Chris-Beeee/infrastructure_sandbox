# 🛠️ Windows Check and Reporting Framework

A robust, lightweight, and modern infrastructure check and reporting framework built with **Python**, **pytest**, and **PowerShell**. 

It enables "Infrastructure as Code"-style assertions for Windows server/workstation administration, collecting details via native PowerShell scripts and rendering gorgeous, color-coded status tables directly in the terminal using the `rich` library.

---

## 📋 Prerequisites & Setup

### 1. System Requirements
- **Windows OS** (with PowerShell 5.1 or newer).
- **Python 3.10+** installed.

### 2. 🔌 Recommended IDE Plugins (PyCharm / VS Code)
If you are opening and editing this repository in an IDE, we highly recommend installing the native **PowerShell** integration plugin to enable syntax highlighting and autocompletion for `.ps1` files:
- **PyCharm**: When prompted, click **"Install"** or go to `Settings ➔ Plugins ➔ Marketplace` and search for **PowerShell**.
- **VS Code**: Install the official **PowerShell** extension from the Extension Marketplace.

---

## 🚀 Quick Start

1. Open a **PowerShell** terminal in the root of this repository.
2. Run the orchestrator script:
   ```powershell
   .\run.ps1
   ```
   *This script will automatically detect and activate the virtual environment (`.venv`), install missing dependencies if needed, and run all infrastructure checks.*

Once execution finishes:
- **Terminal Visuals**: Displays color-coded checks tables.
- **HTML Report**: Automatically generates a standalone, interactive log report at `report.html` in the root folder which you can double-click to open in any web browser!

---

## 📂 Repository Layout

```
infrastructure_sandbox/
├── requirements.txt         # Python dependencies (pytest, rich, pytest-html)
├── pyproject.toml           # Pytest settings & HTML report flags
├── run.ps1                  # PowerShell launcher & venv activator
├── .gitignore               # Excludes caches, venv, and report.html
├── report.html              # Standalone interactive premium HTML report
├── src/                     # Core Python modules
│   ├── powershell_runner.py # executes PowerShell commands & parses JSON output
│   └── utils.py             # prints beautifully formatted Rich terminal tables
└── tests/                   # Infrastructure test suites (pytest validations)
    ├── conftest.py          # central test configuration & target parameters
    ├── test_services.py     # asserts and displays Windows Services status
    └── test_folder_structure.py # matches existing files in a directory against expected files
```

---

## ⚙️ How to Customize Checks

All check parameters are defined cleanly in a single location: [`tests/conftest.py`](file:///c:/Users/cex/PycharmProjects/infrastructure_sandbox/tests/conftest.py).

### 1. Monitor Windows Services
To query more services, add their service name (as it appears in Windows Services / `Get-Service`) to the `target_services` fixture list:
```python
@pytest.fixture
def target_services():
    return [
        "WinRM",
        "wuauserv",
        "Spooler",
        "EventLog",
        "YourCustomServiceName"  # Add any service here
    ]
```

### 2. Validate Folder & File Presence
To inspect a folder and verify that specific files exist, add the path and list of file names to the `folder_checks` fixture dictionary:
```python
@pytest.fixture
def folder_checks():
    return {
        r"C:\Path\To\Your\Directory": [
            "expected_file_1.txt",
            "required_config.json"
        ]
    }
```
If any file is missing, the framework will report it as an assertion failure, displaying exactly which files were absent.
