
import json

from openai import OpenAI

from fs_tools import (
    read_file,
    list_files,
    write_file,
    search_in_file
)


# 1. OpenRouter API connection
api_key = input("Enter your OpenRouter API key: ")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key
)

MODEL = "liquid/lfm-3-1.7b:free"


# 2. Define tools for the LLM
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a PDF, TXT or DOCX file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"}
                },
                "required": ["filepath"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "List files in a directory, optionally filtered by extension.",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory": {"type": "string"},
                    "extension": {"type": "string"}
                },
                "required": ["directory"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Write content to a file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"},
                    "content": {"type": "string"}
                },
                "required": ["filepath", "content"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_in_file",
            "description": "Search for a keyword in a file with surrounding context.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"},
                    "keyword": {"type": "string"}
                },
                "required": ["filepath", "keyword"]
            }
        }
    }
]


# 3. Map tool names to Python functions
AVAILABLE_TOOLS = {
    "read_file": read_file,
    "list_files": list_files,
    "write_file": write_file,
    "search_in_file": search_in_file
}


# 4. Execute the requested Python function
def execute_tool(tool_name, arguments):

    function = AVAILABLE_TOOLS.get(tool_name)

    if function is None:
        return {
            "success": False,
            "error": "Unknown tool"
        }

    try:
        return function(**arguments)

    except Exception as error:
        return {
            "success": False,
            "error": str(error)
        }


# 5. Send query to LLM and handle tool calls
def ask_assistant(user_query):

    messages = [
        {
            "role": "system",
            "content": (
                "You are a resume file assistant. "
                "Use the available tools to read, search, list "
                "and write files. Never claim an operation succeeded "
                "unless the tool result confirms it. "
                "Only access files inside the project directory. "
                "Ask for confirmation before writing or overwriting files."
            )
        },
        {
            "role": "user",
            "content": user_query
        }
    ]

    for _ in range(5):

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto"
        )

        assistant_message = response.choices[0].message

        messages.append(
            assistant_message.model_dump(exclude_none=True)
        )

        if not assistant_message.tool_calls:
            return assistant_message.content

        for tool_call in assistant_message.tool_calls:

            tool_name = tool_call.function.name

            arguments = json.loads(
                tool_call.function.arguments
            )

            result = execute_tool(tool_name, arguments)

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result, default=str)
            })

    return "Maximum tool-calling rounds reached."


# 6. Main application
if __name__ == "__main__":

    print("\nWelcome to LLM File Assistant!")
    print("Type 'exit' to quit.\n")

    while True:

        user_query = input("You: ")

        if user_query.lower() == "exit":
            print("Goodbye!")
            break

        try:
            answer = ask_assistant(user_query)
            print("\nAssistant:", answer, "\n")

        except Exception as error:
            print("Error:", error)
