"""Payments desk: the MCP server built in "What is MCP? | Completely Explained in 28 Minutes".

One tool, one resource and one prompt. All data here is made up for the demo.
"""
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("Payments desk")

# Demo data. In a real bank this lookup would call the core banking system or payments hub.
SAMPLE_PAYMENTS = {
    "PAY-1042": "Failed: the payee's bank rejected the transfer (account details did not match). "
                "The money was not taken from your account.",
    "PAY-1043": "Completed: paid on the same day.",
    "PAY-1044": "Pending: held for a routine security check, usually cleared within 24 hours.",
}

# Demo policy text, not any real bank's policy.
REFUND_AND_DISPUTE_POLICY = """Sample refund and dispute policy (demo only)
1. If a payment fails, the money is not taken, or it is returned within 3 working days.
2. If money left your account but did not arrive, open a dispute within 60 days.
3. We reply to every dispute within 10 working days.
"""


@mcp.tool()
def get_payment_status(reference: str) -> str:
    """Return the current status of a customer payment, by its reference."""
    return SAMPLE_PAYMENTS.get(reference, "not found")


@mcp.resource("policy://refunds")
def refund_policy() -> str:
    """The bank's refund and dispute policy."""
    return REFUND_AND_DISPUTE_POLICY


@mcp.prompt()
def dispute_reply(name: str) -> str:
    """A template for a calm, compliant reply to a customer whose payment failed."""
    return (
        f"Write a calm, compliant reply to {name}, whose payment failed. "
        "Use get_payment_status for the facts and the policy://refunds resource for what happens next. "
        "Do not promise anything the policy does not say."
    )


if __name__ == "__main__":
    mcp.run()  # stdio transport by default
