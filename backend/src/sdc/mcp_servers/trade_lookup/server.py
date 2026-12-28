"""Read-only MCP server: trade_lookup (Sprint 2, increment 2.7).

Run: ``uv run --extra agent python -m sdc.mcp_servers.trade_lookup.server``
"""


def get_trade(trade_id: str) -> dict:
    """Look up a booked trade by trade_id. Read-only."""
    # TODO: call the mock REST service from the synthetic data pack
    return {"trade_id": trade_id, "status": "not_implemented"}


def main() -> None:  # pragma: no cover
    from mcp.server.fastmcp import FastMCP

    mcp = FastMCP("trade_lookup")
    mcp.tool()(get_trade)
    mcp.run()


if __name__ == "__main__":  # pragma: no cover
    main()
