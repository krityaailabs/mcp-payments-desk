"""Start each server over stdio, list what it offers, and call each piece once.

Run from the repo root:  python tests/smoke_test.py
"""
import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters

ROOT = Path(__file__).resolve().parent.parent
PROTOCOL = "2026-07-28"  # the stateless revision the video's chapter 8 covers

CHECKS = {
    "payments_desk": ("get_payment_status", {"reference": "PAY-1042"},
                      "policy://refunds", "dispute_reply", {"name": "Priya"}),
    "healthcare_desk": ("find_open_slots", {"department": "cardiology"},
                        "guidelines://discharge", "patient_summary", {"doctor_notes": "Rest for 3 days."}),
}


async def check(folder: str) -> None:
    tool, tool_args, resource, prompt, prompt_args = CHECKS[folder]
    params = StdioServerParameters(command=sys.executable, args=[str(ROOT / folder / "server.py")])
    async with Client(params) as client:
        print(f"\n== {client.server_info.name} == protocol {client.protocol_version}")
        assert client.protocol_version == PROTOCOL, client.protocol_version

        for t in (await client.list_tools()).tools:
            print(f"tool      {t.name}: {t.description}")
            print(f"          schema {t.input_schema}")
        for r in (await client.list_resources()).resources:
            print(f"resource  {r.uri}")
        for p in (await client.list_prompts()).prompts:
            print(f"prompt    {p.name}")

        result = await client.call_tool(tool, tool_args)
        assert not result.is_error, result
        print(f"call      {tool}({tool_args}) -> {[c.text for c in result.content]}")
        body = await client.read_resource(resource)
        print(f"read      {resource} -> {body.contents[0].text.splitlines()[0]}")
        msg = await client.get_prompt(prompt, prompt_args)
        print(f"prompt    {prompt} -> {msg.messages[0].content.text[:70]}...")


async def main() -> None:
    for folder in CHECKS:
        await check(folder)
    print("\nAll checks passed.")


if __name__ == "__main__":
    asyncio.run(main())
