from mcp.server.fastmcp import FastMCP
from db_tools import list_tables, describe_table, get_sample_data

mcp = FastMCP("SQLite-Manager")


@mcp.tool()
def mcp_list_tables():
    """List all tables in the SQLite database."""
    return list_tables()


@mcp.tool()
def mcp_describe_table(table_name: str):
    """Describe columns of a given table."""
    return describe_table(table_name)


@mcp.tool()
def mcp_get_sample_data(table_name: str, limit: int = 5):
    """Return sample rows from a table."""
    return get_sample_data(table_name, limit)


if __name__ == "__main__":
    mcp.run()
