"""Healthcare desk: the same three building blocks as the payments desk, in another sector.

All data here is made up for the demo. It is not medical advice.
"""
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("Healthcare desk")

# Demo data. In a real hospital this lookup would call the scheduling system.
SAMPLE_SLOTS = {
    "cardiology": ["Mon 09:30", "Mon 14:00", "Wed 11:15"],
    "dermatology": ["Tue 10:00", "Thu 16:30"],
    "orthopaedics": ["Fri 08:45"],
}

# Demo guidelines, not any real hospital's guidance.
DISCHARGE_GUIDELINES = """Sample discharge guidelines (demo only)
1. Give the patient a written list of their medicines, doses and times.
2. Book a follow-up appointment before the patient leaves.
3. Tell the patient which warning signs mean they should come back straight away.
"""


@mcp.tool()
def find_open_slots(department: str) -> list[str]:
    """Return the open appointment slots for a hospital department."""
    return SAMPLE_SLOTS.get(department.lower(), [])


@mcp.resource("guidelines://discharge")
def discharge_guidelines() -> str:
    """The hospital's discharge guidelines."""
    return DISCHARGE_GUIDELINES


@mcp.prompt()
def patient_summary(doctor_notes: str) -> str:
    """Turn a doctor's notes into a patient-friendly summary."""
    return (
        "Rewrite these doctor's notes as a short, plain-language summary for the patient. "
        "Keep every medicine, dose and follow-up date exactly as written, and add nothing new.\n\n"
        f"Notes:\n{doctor_notes}"
    )


if __name__ == "__main__":
    mcp.run()  # stdio transport by default
