param (
    [Parameter(Mandatory=$true)]
    [string]$FolderPath,
    [switch]$Recurse
)

if (-not (Test-Path -Path $FolderPath -PathType Container)) {
    $errObj = @{
        Error = "DirectoryNotFound"
        Message = "The folder path '$FolderPath' does not exist or is not a directory."
    }
    $errObj | ConvertTo-Json -Compress
    exit 1
}

$files = Get-ChildItem -Path $FolderPath -File -Recurse:$Recurse

$result = $files | ForEach-Object {
    # Calculate relative path
    $relative = $_.FullName.Substring($FolderPath.TrimEnd('\').Length + 1)
    
    [PSCustomObject]@{
        Name         = $_.Name
        RelativePath = $relative
        FullName     = $_.FullName
        Length       = $_.Length
        LastWriteTime = $_.LastWriteTime.ToString("o") # ISO-8601 string
    }
}

if ($null -eq $result) {
    # Return empty array json
    "[]"
} else {
    $result | ConvertTo-Json -Compress
}
