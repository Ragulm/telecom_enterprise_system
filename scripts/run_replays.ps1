# Run 10 ADK replay iterations to validate stability
$root = Resolve-Path "$PSScriptRoot\.."
Set-Location $root
& .\.venv\Scripts\Activate.ps1
for ($i=1; $i -le 10; $i++) {
    Write-Host "=== RUN $i ==="
    adk run agents/telecom_agent --replay agents/telecom_agent/replay.json
    if ($LASTEXITCODE -ne 0) { Write-Host "REPLAY-FAIL: $i" } else { Write-Host "REPLAY-OK: $i" }
    Start-Sleep -Seconds 1
}
