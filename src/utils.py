from rich.console import Console
from rich.table import Table

console = Console()

def display_services_report(services: list):
    """Prints a beautiful, modern terminal table of Windows services and their states."""
    table = Table(
        title="[bold royal_blue1]Windows Services Status Report[/bold royal_blue1]",
        title_justify="center",
        show_header=True,
        header_style="bold cyan",
        border_style="deep_sky_blue1"
    )
    
    table.add_column("Service Name", style="white", min_width=20)
    table.add_column("Display Name", style="grey70", min_width=30)
    table.add_column("Status", justify="center", min_width=12)
    table.add_column("Startup Type", justify="center", min_width=15)

    for svc in services:
        name = svc.get("Name", "Unknown")
        display_name = svc.get("DisplayName", "Unknown")
        status = svc.get("Status", "Unknown")
        start_type = svc.get("StartType", "Unknown")

        # Color-coded status formatting
        if status == "Running":
            status_str = "[bold green]Running[/bold green]"
        elif status == "Stopped":
            status_str = "[bold yellow]Stopped[/bold yellow]"
        elif status == "Disabled":
            status_str = "[bold red]Disabled[/bold red]"
        elif status == "NotFound":
            status_str = "[bold magenta]Not Found[/bold magenta]"
        else:
            status_str = f"[grey50]{status}[/grey50]"

        table.add_row(name, display_name, status_str, start_type)

    console.print()
    console.print(table)
    console.print()

def display_folder_check_report(folder_path: str, expected_files: list, existing_files: list, missing_files: list):
    """Prints an elegant terminal report of folder validation."""
    table = Table(
        title=f"[bold violet]Folder Integrity Check: {folder_path}[/bold violet]",
        title_justify="left",
        show_header=True,
        header_style="bold hot_pink",
        border_style="purple"
    )
    
    table.add_column("Expected File", style="white", min_width=30)
    table.add_column("Status", justify="center", min_width=15)
    table.add_column("Details", style="grey70", min_width=25)

    # Compile the status of each expected file
    for filename in expected_files:
        if filename in missing_files:
            status_str = "[bold red]Missing[/bold red]"
            details = "[red]File was not found in directory[/red]"
        else:
            status_str = "[bold green]Present[/bold green]"
            # Find file metadata if available
            match = next((f for f in existing_files if f.get("RelativePath") == filename or f.get("Name") == filename), None)
            if match:
                size_kb = round(match.get("Length", 0) / 1024, 2)
                details = f"[green]Size: {size_kb} KB[/green]"
            else:
                details = "Present"
        
        table.add_row(filename, status_str, details)

    console.print()
    console.print(table)
    
    # Also report unexpected extra files if there are any
    extra_files = [f.get("RelativePath") for f in existing_files if f.get("RelativePath") not in expected_files and f.get("Name") not in expected_files]
    if extra_files:
        console.print(f"[bold yellow]Note:[/bold yellow] Found [bold cyan]{len(extra_files)}[/bold cyan] other file(s) not in the expected list:")
        for extra in extra_files[:10]:
            console.print(f"  [grey50]- {extra}[/grey50]")
        if len(extra_files) > 10:
            console.print(f"  [grey50]... and {len(extra_files) - 10} more[/grey50]")
    console.print()
