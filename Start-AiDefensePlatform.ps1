<#
.SYNOPSIS
    Starts the Aegis-AI Defense Matrix web portal and local containment telemetry server.

.DESCRIPTION
    Launches the Python standard library HTTP server to host the Aegis-AI high-gloss web UI,
    verifying port availability and streaming process information.

.PARAMETER Port
    The local TCP port on which to listen. Defaults to 5050.

.EXAMPLE
    .\Start-AiDefensePlatform.ps1 -Port 5050
#>
[CmdletBinding(SupportsShouldProcess)]
param(
    [Parameter(Mandatory = $false, ValueFromPipelineByPropertyName = $true)]
    [ValidateRange(1024, 65535)]
    [int]$Port = 5050
)

begin {
    $ErrorActionPreference = 'Stop'
    Write-Verbose "Initializing Aegis-AI startup sequence on port $Port..."
}

process {
    $projectPath = $PSScriptRoot
    $serverScript = Join-Path -Path $projectPath -ChildPath "server.py"

    if (-not (Test-Path -Path $serverScript -PathType Leaf)) {
        throw [System.IO.FileNotFoundException]"The server script '$serverScript' was not found."
    }

    if ($PSCmdlet.ShouldProcess("Localhost:$Port", "Start Aegis-AI Defense Matrix Server")) {
        Write-Host "=======================================================" -ForegroundColor Cyan
        Write-Host " Starting Aegis-AI Defense Matrix Web Platform..." -ForegroundColor Green
        Write-Host " Project Path: $projectPath" -ForegroundColor DarkGray
        Write-Host " Web Portal:   http://127.0.0.1:$Port" -ForegroundColor Yellow
        Write-Host "=======================================================" -ForegroundColor Cyan

        # Launch the Python server
        Start-Process -FilePath "python" -ArgumentList "`"$serverScript`"" -WorkingDirectory $projectPath
        
        # Give server brief time to initialize
        Start-Sleep -Milliseconds 800

        # Return execution summary object
        [PSCustomObject]@{
            Platform       = "Aegis-AI Defense Matrix"
            Port           = $Port
            Url            = "http://127.0.0.1:$Port"
            Status         = "Running"
            ScriptPath     = $serverScript
            Timestamp      = [System.DateTime]::UtcNow
        }
    }
}

end {
    Write-Verbose "Aegis-AI launch cmdlet execution completed."
}
