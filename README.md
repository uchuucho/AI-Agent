# AI Coding Agent

A terminal-based AI coding agent powered by Google Gemini. The agent operates autonomously within a sandboxed working directory, using tool calls to read files, write files, list directories, and execute Python scripts — all in a loop until it completes your request.

## How It Works

The agent runs a multi-turn conversation loop with Gemini. On each iteration, the model either:

- Makes one or more **function calls** (to inspect or modify the codebase), or
- Returns a **final text response** when it's done.

The loop continues until a final response is produced or the maximum iteration limit is reached.

## Features

- List files and directories within the working directory
- Read file contents (truncated at 10,000 characters)
- Write or overwrite files
- Execute Python files with optional arguments
- Path traversal protection — all operations are sandboxed to the working directory
- Optional verbose mode for debugging token usage and function responses

## Requirements

- Python 3.11+
- [uv](https://github.com/astral-sh/uv) for dependency management
- A [Google Gemini API key](https://aistudio.google.com/)

## Setup

1. Clone the repository.
2. Create a `.env` file in the project root:

```
GEMINI_API_KEY=your_api_key_here
```

3. Install dependencies:

```bash
uv sync
```

## Usage

```bash
uv run main.py "Your prompt here"
```

**Optional flags:**

```bash
uv run main.py "Your prompt here" --verbose
```

Verbose mode prints token counts and function call responses for each iteration.

## Example

```bash
uv run main.py "Fix the bug: 3 + 7 * 2 shouldn't be 20"
```

The agent will scan the working directory, locate the relevant source file, identify the bug, patch it, and verify the fix by running the code.

## Configuration

Edit `config.py` to adjust:

| Variable | Default | Description |
|---|---|---|
| `MAX_CHARS` | `10000` | Max characters read from any file |
| `WORKING_DIR` | `./calculator` | The sandboxed working directory |
| `MAX_ITERS` | `20` | Max agent loop iterations |

## Project Structure

```
.
├── main.py               # Entry point and agent loop
├── call_function.py      # Dispatches Gemini function calls
├── config.py             # Global configuration
├── prompts.py            # System prompt for the agent
├── functions/
│   ├── get_file_content.py
│   ├── get_files_info.py
│   ├── run_python_file.py
│   └── write_file.py
└── calculator/           # Example working directory (sandboxed)
    ├── main.py
    └── pkg/
        ├── calculator.py
        └── render.py
```

## Security

All file and execution operations are restricted to the configured `WORKING_DIR`. Any attempt by the agent to access paths outside that directory is rejected with an error returned to the model.

## Credits

Built by following the [Build an AI Agent from Scratch](https://www.boot.dev) course on [Boot.dev](https://www.boot.dev). All credit to the Boot.dev team for the curriculum and project design.
