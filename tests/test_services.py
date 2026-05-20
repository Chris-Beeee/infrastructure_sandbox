import pytest
from src.powershell_runner import run_powershell_script
from src.utils import display_services_report

def test_windows_services_status(target_services):
    """
    Retrieves the status of target Windows services, prints a rich console report,
    and runs assertions on their states.
    """
    # 1. Run PowerShell script to get status of target services
    services_data = run_powershell_script("Get-WindowsServices.ps1", {"ServiceNames": target_services})
    
    # Handle the case where a single object is returned instead of a list (json decoding)
    if isinstance(services_data, dict):
        services_data = [services_data]

    # 2. Display our beautifully styled Rich report in the console
    display_services_report(services_data)

    # 3. Assertions
    # Ensure all services were processed
    assert len(services_data) > 0, "No services data was returned from the PowerShell runner."

    for svc in services_data:
        name = svc.get("Name")
        status = svc.get("Status")
        
        # Check that the service actually exists on the machine
        assert status != "NotFound", f"Critical Service '{name}' does not exist on this machine!"
        
        # Assert specific service states if required (e.g. EventLog should always be Running)
        if name.lower() == "eventlog":
            assert status == "Running", f"System EventLog service is '{status}', but it must be Running!"
        
        # Log status details in pytest stdout
        print(f"Service Check: {name} | Status: {status} | Startup: {svc.get('StartType')}")
