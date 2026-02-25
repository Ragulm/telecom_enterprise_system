# Starts APIs and MCP servers in new PowerShell windows, waits for ports, then runs the ADK replay
param()

$venv = Join-Path $PSScriptRoot "..\.venv\Scripts\Activate.ps1"
if (-Not (Test-Path $venv)) {
    Write-Error "Virtualenv activation script not found: $venv"
    exit 1
}

function Start-Windowed {
    param($cmd)
    Start-Process powershell -ArgumentList "-NoExit","-Command","cd $PSScriptRoot\..; .\\.venv\\Scripts\\Activate.ps1; $cmd"
}

function Wait-Port {
    param($port, $host = "127.0.0.1")
    while (-not (Test-NetConnection -ComputerName $host -Port $port -WarningAction SilentlyContinue).TcpTestSucceeded) {
        Start-Sleep -Milliseconds 300
    }
}

# Start APIs
Start-Windowed ".\\.venv\\Scripts\\uvicorn.exe api_services.crm_api:app --port 9001 --log-level info"
Start-Windowed ".\\.venv\\Scripts\\uvicorn.exe api_services.order_api:app --port 9002 --log-level info"
Start-Windowed ".\\.venv\\Scripts\\uvicorn.exe api_services.provisioning_api:app --port 9003 --log-level info"

# Start MCP servers
Start-Windowed "python mcp_servers\\crm_mcp_server.py"
Start-Windowed "python mcp_servers\\order_mcp_server.py"
Start-Windowed "python mcp_servers\\provisioning_mcp_server.py"

# Wait for services
Write-Host "Waiting for APIs..."
Wait-Port -port 9001
Wait-Port -port 9002
Wait-Port -port 9003
Write-Host "APIs are up. Waiting for MCP servers..."
Wait-Port -port 9401
Wait-Port -port 9402
Wait-Port -port 9403
Write-Host "All services are listening. Running ADK replay in foreground..."

# Run ADK replay in this window so we can see output
. .\.venv\Scripts\Activate.ps1
adk run agents/telecom_agent --replay agents/telecom_agent/replay.json
