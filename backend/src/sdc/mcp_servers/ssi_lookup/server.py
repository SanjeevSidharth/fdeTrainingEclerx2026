"""Read-only MCP server: ssi_lookup (Sprint 2, increment 2.7).

Run: ``uv run --extra agent python -m sdc.mcp_servers.ssi_lookup.server``
"""


def get_ssi(counterparty: str) -> dict:
    """Look up standing settlement instructions for a counterparty. Read-only."""
    # TODO: call the mock REST service from the synthetic data pack
    return {"counterparty": counterparty, "status": "not_implemented"}


def main() -> None:  # pragma: no cover
    from mcp.server.fastmcp import FastMCP

    mcp = FastMCP("ssi_lookup")
    mcp.tool()(get_ssi)
    mcp.run()


if __name__ == "__main__":  # pragma: no cover
    main()
