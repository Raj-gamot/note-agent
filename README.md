# Note Keeper Agent

A simple AI agent built in Python that manages notes through plain conversation. Instead of using fixed commands, you talk to it normally and the AI decides which tool to use.

I built this as a beginner project to learn how AI agents work: the loop of thinking, calling tools, and reading results.

## What it can do

| You say | The agent does |
|---|---|
| "Remember that my exam is on Friday" | Saves a note (`add_note`) |
| "What notes do I have?" | Lists all notes (`list_notes`) |
| "When is my exam?" | Searches notes and answers (`search_notes`) |
| "What is 2+2?" | Answers directly, with no tool needed |

## How it works

1. You send a message.
2. The AI model decides whether it needs a tool.
3. If so, it asks for the tool, and my Python code runs it.
4. The result goes back to the model.
5. This repeats until the model has a final answer, which is shown to you.

The model never runs anything itself. It only requests tools, and the code decides what is allowed.

## Tech used

- Python
- Groq API (free tier) through the `openai` Python library
- Model: `openai/gpt-oss-20b`

## How to run

1. Install Python 3 and clone this repo.
2. Install the library:
   ```
   pip install openai
   ```
3. Get a free API key at [console.groq.com/keys](https://console.groq.com/keys).
4. Set the key in your terminal.

   Windows PowerShell:
   ```
   $env:GROQ_API_KEY="your_key_here"
   ```
   Mac/Linux:
   ```
   export GROQ_API_KEY="your_key_here"
   ```
5. Start the agent:
   ```
   python agent.py
   ```
6. Type `quit` to exit.

Never put your API key inside the code or upload it to GitHub.

## Limitations

- Notes are stored in memory, so they are lost when the program closes.
- It runs in the terminal only.
- Free-tier models have rate limits, and model names can change. If you get a 404 error, check the current model list at [console.groq.com/docs/models](https://console.groq.com/docs/models) and update the `MODEL` line.

## Ideas for next steps

- Save notes to a file so they persist
- Add a `delete_note` tool
- Add tools for the current time and live weather
- Build a simple web or mobile interface

## Author

Built by YOUR NAME as a learning project.
