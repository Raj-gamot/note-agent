import os
import json
from openai import OpenAI

api_key = os.environ.get("GROQ_API_KEY")
if not api_key:
    raise RuntimeError("Set the GROQ_API_KEY environment variable before running this script.")

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=api_key,
)
MODEL = "openai/gpt-oss-20b"

NOTES = []

tools = [
    {"type": "function", "function": {
        "name": "add_note",
        "description": "Save a new note",
        "parameters": {
            "type": "object",
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
        },
    }},
    {"type": "function", "function": {
        "name": "list_notes",
        "description": "Show all saved notes",
        "parameters": {"type": "object", "properties": {}},
    }},
    {"type": "function", "function": {
        "name": "search_notes",
        "description": "Find notes containing a keyword",
        "parameters": {
            "type": "object",
            "properties": {"keyword": {"type": "string"}},
            "required": ["keyword"],
        },
    }},
]

def run_tool(name, args):
    if name == "add_note":
        NOTES.append(args["text"])
        return "Note saved."
    if name == "list_notes":
        return str(NOTES) if NOTES else "No notes yet."
    if name == "search_notes":
        found = [n for n in NOTES if args["keyword"].lower() in n.lower()]
        return str(found) if found else "Nothing found."
    return "Unknown tool."

def run_agent(messages):
    for _ in range(10):  # safety limit
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=tools,
        )
        msg = response.choices[0].message
        messages.append(msg)

        # No tool requested = agent is finished
        if not msg.tool_calls:
            return msg.content

        for call in msg.tool_calls:
            args = json.loads(call.function.arguments)
            print(f"  [tool] {call.function.name} {args}")
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": run_tool(call.function.name, args),
            })
    return "Stopped: too many steps."

messages = [{"role": "system",
             "content": "You are a friendly note-keeping assistant. Use your tools to manage notes."}]

print("Note Keeper ready. Type 'quit' to exit.")
while True:
    user = input("\nYou: ")
    if user.lower() == "quit":
        break
    messages.append({"role": "user", "content": user})
    print("Agent:", run_agent(messages))