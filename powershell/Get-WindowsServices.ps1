param (
    [string[]]$ServiceNames = @()
)

$services = @()

if ($ServiceNames.Count -gt 0) {
    foreach ($name in $ServiceNames) {
        try {
            $svc = Get-Service -Name $name -ErrorAction Stop
            $services += $svc
        } catch {
            # Service not found - output a placeholder with Status = 'NotFound'
            $services += [PSCustomObject]@{
                Name        = $name
                DisplayName = "Not Found"
                Status      = "NotFound"
                StartType   = "Unknown"
            }
        }
    }
} else {
    $services = Get-Service
}

# Select and transform to standard properties
$result = $services | ForEach-Object {
    [PSCustomObject]@{
        Name        = $_.Name
        DisplayName = $_.DisplayName
        Status      = $_.Status.ToString()
        StartType   = $_.StartType.ToString()
    }
}

# Convert to JSON for Python parsing
$result | ConvertTo-Json -Compress
