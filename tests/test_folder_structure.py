import pytest
import os
from src.powershell_runner import run_powershell_script
from src.utils import display_folder_check_report

def test_folder_structure_integrity(folder_checks):
    """
    Verifies that target folders exist and contain the list of expected files,
    then logs a rich validation table.
    """
    assert len(folder_checks) > 0, "No folder check configurations were provided."

    for folder_path, expected_files in folder_checks.items():
        # 1. Fetch file list from PowerShell script
        # We pass Recurse=True so we can check sub-paths if the user specified relative paths in subfolders
        try:
            files_list = run_powershell_script("Get-FolderFiles.ps1", {
                "FolderPath": folder_path,
                "Recurse": True
            })
        except RuntimeError as e:
            # Handle directory missing error (raised by the script Test-Path check)
            pytest.fail(f"Folder Integrity Failure: Target folder '{folder_path}' does not exist. Details: {e}")

        if isinstance(files_list, dict):
            # Single file returned
            files_list = [files_list]
        elif not isinstance(files_list, list):
            files_list = []

        # Get list of existing relative paths and base names for mapping
        existing_rel_paths = {f.get("RelativePath") for f in files_list if f.get("RelativePath")}
        existing_names = {f.get("Name") for f in files_list if f.get("Name")}

        # 2. Determine missing files
        missing_files = []
        for expected in expected_files:
            # Match either as direct relative path or simple filename
            if expected not in existing_rel_paths and expected not in existing_names:
                missing_files.append(expected)

        # 3. Print our beautifully formatted Rich console report
        display_folder_check_report(folder_path, expected_files, files_list, missing_files)

        # 4. Perform assertion on missing files
        if len(missing_files) > 0:
            pytest.fail(
                f"Folder '{folder_path}' is missing expected file(s): {', '.join(missing_files)}",
                pytrace=False
            )
