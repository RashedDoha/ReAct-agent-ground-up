TOOLS = [
    {
        "name": "calculate_sum",
        "description": "Calculates the sum of two numbers",
        "input_schema": {
            "type": "object",
            "properties": {
                "a": {"type": "number", "description": "The first number"},
                "b": {"type": "number", "description": "The second number"},
            },
            "required": ["a", "b"],
        },
        "additionalProperties": False,
    },
    {
        "name": "execute_code",
        "description": "Executes the given code",
        "input_schema": {
            "type": "object",
            "properties": {
                "code": {"type": "string", "description": "The code to execute"}
            },
            "required": ["code"],
        },
        "additionalProperties": False,
    },
    {
        "name": "search_web",
        "description": "Searches the web for the given query",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "The search query"}
            },
            "required": ["query"],
        },
        "additionalProperties": False,
    },
]


def get_tools():
    return TOOLS
