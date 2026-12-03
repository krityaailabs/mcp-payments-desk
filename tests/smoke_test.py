"""Start each server over stdio, list what it offers, and call each piece once.

Run from the repo root:  python tests/smoke_test.py
"""
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parent.parent

CHECKS = {
    "payments_desk": ("get_payment_status", {"reference": "PAY-1042"},
                      "policy://refunds", "dispute_reply", {"name": "Priya"}),
    "healthcare_desk": ("find_open_slots", {"department": "cardiology"},
                        "guidelines://discharge", "patient_summary", {"doctor_notes": "Rest for 3 days."}),
}


async def check(folder: str) -> None:
    tool, tool_args, resource, prompt, prompt_args = CHECKS[folder]
    params = StdioServerParameters(command=sys.executable, args=[str(ROOT / folder / "server.py")])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            info = await session.initialize()
            print(f"\n== {info.serverInfo.name} ==")

            tools = await session.list_tools()
            for t in tools.tools:
                print(f"tool      {t.name}: {t.description}")
                print(f"          schema {t.inputSchema}")
            resources = await session.list_resources()
            for r in resources.resources:
                print(f"resource  {r.uri}")
            prompts = await session.list_prompts()
            for p in prompts.prompts:
                print(f"prompt    {p.name}")

            result = await session.call_tool(tool, tool_args)
            assert not result.isError, result
            print(f"call      {tool}({tool_args}) -> {result.content[0].text}")
            body = await session.read_resource(resource)
            print(f"read      {resource} -> {body.contents[0].text.splitlines()[0]}")
            msg = await session.get_prompt(prompt, prompt_args)
            print(f"prompt    {prompt} -> {msg.messages[0].content.text[:70]}...")


async def main() -> None:
    for folder in CHECKS:
        await check(folder)
    print("\nAll checks passed.")


if __name__ == "__main__":
    asyncio.run(main())
