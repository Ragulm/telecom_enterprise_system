# Telecom Enterprise MCP System

Enterprise telecom workflow simulation using:

- Google ADK Agent
- MCP Servers
- FastAPI backend
- SQLite Database

Architecture:

User → Agent → MCP → FastAPI → Database

## Quickstart

1. Create and activate the project's virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-pinned.txt
```

2. Start the backend APIs (each in its own terminal):

```powershell
#.venv\Scripts\uvicorn.exe api_services.crm_api:app --port 9001
#.venv\Scripts\uvicorn.exe api_services.order_api:app --port 9002
#.venv\Scripts\uvicorn.exe api_services.provisioning_api:app --port 9003
```

3. Start MCP servers (separate terminals):

```powershell
.venv\Scripts\python.exe mcp_servers\crm_mcp_server.py
.venv\Scripts\python.exe mcp_servers\order_mcp_server.py
.venv\Scripts\python.exe mcp_servers\provisioning_mcp_server.py
```

4. (Optional) Start the ADK web UI:

```powershell
adk web --port 8000
```

5. Run the agent (replay) to exercise flows:

```powershell
adk run agents/telecom_agent --replay agents/telecom_agent/replay.json
```

Or use the helper script to run multiple replays:

```powershell
powershell -File scripts\run_replays.ps1
```

## Pinned dependencies

Use the provided pinned file to ensure stability during testing:

- `requirements-pinned.txt` (includes `anyio==4.11.0`, `mcp==1.26.0`, `httpx==0.28.1`, etc.)

Install with:

```powershell
pip install -r requirements-pinned.txt
```

## Site-package changes (local remediation)

During debugging an anyio cancel-scope RuntimeError was observed on shutdown. A local, temporary remediation was applied to the ADK site-package to avoid noisy runtime errors while we implement a safer teardown:

- File inspected/edited: `google.adk.tools.mcp_tool.session_context` (local venv site-packages)
- Change: refactored `SessionContext` to initialize and cleanup within the same async task to avoid cross-task cancel-scope exits. This is a local patch; upstream fix may be available in future ADK releases.

If you prefer not to modify site-packages, pin `anyio==4.11.0` as a mitigation.

## Troubleshooting

- If MCP servers fail to connect, ensure services use `127.0.0.1` rather than `localhost` on Windows to avoid name-resolution issues.
- Inspect agent logs in your temp directory (example path printed when running replays) for detailed handshake messages.
- Use `python scripts\inspect_sessions.py` to view `function_response` events stored in the session DB.

## Next steps

- Validate the refactored `SessionContext` with a 10-run replay batch (`scripts\run_replays.ps1`). If the anyio error persists, retain the local remediation and open an upstream issue/PR with ADK maintainers.
- Add this README and `requirements-pinned.txt` to version control once validated.