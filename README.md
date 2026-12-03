# MCP Payments Desk

The working code from **"What is MCP? | Completely Explained in 28 Minutes"** by Kritya AI Labs (chapter 9, *Build your own MCP server in Python*, at 19:33).

It is a small MCP server for a bank's support assistant. A customer asks *"My payment to my landlord failed this morning. What happened, and will I get my money back?"* and the assistant answers from real tools and real policy instead of guessing.

The same three building blocks, in a second sector, are in [`healthcare_desk/`](healthcare_desk/server.py).

> **All data in this repo is made up for the demo.** The payments, the refund policy, the appointment slots and the discharge guidelines are samples. They are not any real bank's or hospital's data or policy, and nothing here is financial or medical advice.

## What's inside

| Building block | Payments desk | Healthcare desk |
|-|-|-|
| **Tool** (the model can call it) | `get_payment_status(reference)` | `find_open_slots(department)` |
| **Resource** (read-only knowledge) | `policy://refunds`: refund and dispute policy | `guidelines://discharge`: discharge guidelines |
| **Prompt** (a reusable template) | `dispute_reply(name)`: a calm, compliant reply | `patient_summary(doctor_notes)`: a patient-friendly summary |

Two things the video points out, which you can see in the code:

- **The docstring is not decoration.** It becomes the tool description that the model reads.
- **The type hints become the JSON schema.** `reference: str` turns into `{"reference": {"type": "string"}}`, and the SDK builds it for you.

## Quick start

You need Python 3.10 or newer.

```bash
git clone https://github.com/krityaailabs/mcp-payments-desk.git
cd mcp-payments-desk
python -m venv .venv
```

Activate the virtual environment:

```bash
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

Install and check that everything works:

```bash
pip install -r requirements.txt
python tests/smoke_test.py
```

The smoke test starts each server, lists its tools, resources and prompts, and calls each one once. It ends with `All checks passed.`

## Test it with the MCP Inspector

The Inspector is a small web tool from the MCP project. It connects to your server, lists what it offers, and lets you call each piece by hand. Always test here before you plug a server into an AI app.

You need Node.js for this one:

```bash
npx @modelcontextprotocol/inspector python payments_desk/server.py
```

Open the link it prints, connect, then try the `get_payment_status` tool with the reference `PAY-1042`.

Sample references to try: `PAY-1042` (failed), `PAY-1043` (completed), `PAY-1044` (pending). Anything else returns `not found`.

## Add it to your AI app

Each app has a small JSON config with the command that starts your server. Ready-made examples are in [`config/`](config/):

| App | Example file | Where it goes |
|-|-|-|
| Claude Desktop | [`claude_desktop_config.json`](config/claude_desktop_config.json) | Settings → Developer → Edit Config |
| Cursor | [`cursor_mcp.json`](config/cursor_mcp.json) | `.cursor/mcp.json` in your project |
| VS Code (Copilot) | [`vscode_mcp.json`](config/vscode_mcp.json) | `.vscode/mcp.json` in your project |

Replace `C:/path/to/mcp-payments-desk` with where you cloned the repo. Point `command` at the Python **inside `.venv`**, so the app uses the Python that has `mcp` installed. On macOS and Linux that is `.venv/bin/python`.

Restart the app. Then ask it *"Why did my payment PAY-1042 fail?"* and watch it call your code.

## Using mcp 2.x

This repo pins `mcp<2`, because the video uses `FastMCP` from version 1. In `mcp` 2.x, `FastMCP` was renamed to `MCPServer`, so the video's import fails there. If you want version 2, change two lines in each server:

```python
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("Payments desk")
```

The decorators (`@mcp.tool()`, `@mcp.resource(...)`, `@mcp.prompt()`) and `mcp.run()` stay the same. Then install with `pip install "mcp>=2"`. For the rest of the changes, see the [official migration guide](https://py.sdk.modelcontextprotocol.io/v2/migration/#fastmcp-renamed-to-mcpserver).

## Before you use this pattern for real

- **Start read-only.** Checking a status is safe. Moving money or changing a patient record is not. Those actions belong behind strong authentication and an explicit human approval.
- **Don't mirror your whole API one to one.** Design tools around the tasks users actually want done. Five well-described tools beat fifty confusing ones, because every tool description takes up space in the model's context window and makes it harder for the model to pick the right one.
- **Treat tool descriptions as security-sensitive.** The model reads them, and the user never does. The video's *security traps* chapter (23:37) explains why.

## Project layout

```
payments_desk/server.py     the server from the video
healthcare_desk/server.py   the same pattern for healthcare
config/                     host config examples
tests/smoke_test.py         starts each server over stdio and calls every piece
requirements.txt
```

## License

[MIT](LICENSE) © 2026 Kritya AI Labs
