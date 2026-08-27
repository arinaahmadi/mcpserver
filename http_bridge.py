from fastapi import FastAPI
from pydantic import BaseModel
from db_tools import list_tables, describe_table, get_sample_data

app = FastAPI(title="SQLite HTTP Bridge")


class DescribeTableInput(BaseModel):
    table_name: str


class SampleDataInput(BaseModel):
    table_name: str
    limit: int = 5
    order_by: str | None = None
    order_dir: str = "ASC"


@app.get("/spec")
def get_spec():
    return {
        "tools": [
            {
                "name": "list_tables",
                "description": "List all tables in the SQLite database",
                "inputSchema": {
                    "type": "object",
                    "properties": {},
                },
            },
            {
                "name": "describe_table",
                "description": "Describe columns of a table",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "table_name": {"type": "string"},
                    },
                    "required": ["table_name"],
                },
            },
            {
                "name": "get_sample_data",
                "description": "Get sample rows from a table, with optional ordering",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "table_name": {"type": "string"},
                        "limit": {"type": "integer", "default": 5},
                        "order_by": {"type": "string"},
                        "order_dir": {
                            "type": "string",
                            "enum": ["ASC", "DESC"],
                            "default": "ASC"
                        },
                    },
                    "required": ["table_name"],
                },
            }        ]
    }


@app.post("/tool/list_tables")
def http_list_tables():
    return {"result": list_tables()}


@app.post("/tool/describe_table")
def http_describe_table(data: DescribeTableInput):
    return {"result": describe_table(data.table_name)}


@app.post("/tool/get_sample_data")
def http_get_sample_data(data: SampleDataInput):
    return {
        "result": get_sample_data(
            data.table_name,
            data.limit,
            data.order_by,
            data.order_dir
        )
    }