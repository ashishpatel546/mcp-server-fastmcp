# FastMCP Multi-Server Demo

A demonstration project showcasing multi-server MCP (Model Context Protocol) communication using FastMCP, LangChain, and OpenAI. This project creates two MCP servers (Math and Weather) and demonstrates how to interact with them through an intelligent agent.

## Features

- **Math Server**: Provides basic arithmetic operations (addition, multiplication)
- **Weather Server**: Provides weather information for cities
- **Multi-Server Client**: Demonstrates communication with multiple MCP servers simultaneously
- **AI Agent Integration**: Uses LangChain and OpenAI to create an intelligent agent that can use tools from both servers

## Prerequisites

- Python 3.13 or higher
- OpenAI API key
- uv (Python package manager)

## Installation

### 1. Install uv (if not already installed)

#### macOS/Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

#### Windows:

```bash
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

#### Alternative installation methods:

- Using pip: `pip install uv`
- Using conda: `conda install -c conda-forge uv`
- Using homebrew (macOS): `brew install uv`

For more installation options, visit [uv documentation](https://docs.astral.sh/uv/getting-started/installation/).

### 2. Clone and Setup Project

```bash
git clone git@github.com:ashishpatel546/mcp-server-fastmcp.git
cd fast-mcp
```

### 3. Create Virtual Environment

```bash
# Create virtual environment with uv
uv venv

# Activate virtual environment
# On macOS/Linux:
source .venv/bin/activate
# On Windows:
# .venv\Scripts\activate
```

### 4. Install Dependencies

```bash
# Install all project dependencies
uv pip install -r pyproject.toml
```

### 5. Setup Environment Variables

Create a `.env` file in the project root:

```bash
touch .env
```

Add your OpenAI API key to the `.env` file:

```
OPENAI_API_KEY=your_openai_api_key_here
```

## Usage

The project consists of three main components:

### 1. Math Server (`mathserver.py`)

Provides arithmetic operations via stdio transport.

```bash
python mathserver.py
```

### 2. Weather Server (`weather.py`)

Provides weather information via HTTP transport.

```bash
python weather.py
```

### 3. Client (`client.py`)

Demonstrates multi-server communication with an AI agent.

```bash
python client.py
```

## Project Structure

```
fast-mcp/
├── client.py          # Multi-server MCP client with AI agent
├── main.py            # Basic entry point
├── mathserver.py      # Math operations MCP server (stdio)
├── weather.py         # Weather information MCP server (HTTP)
├── pyproject.toml     # Project dependencies and configuration
├── requirement.txt    # Requirements file
├── uv.lock           # uv lock file
├── README.md         # This file
└── .env              # Environment variables (create this)
```

## How It Works

1. **Math Server**: Runs as a stdio-based MCP server providing `add()` and `multiply()` functions
2. **Weather Server**: Runs as an HTTP-based MCP server providing weather information
3. **Client**: Creates a multi-server MCP client that connects to both servers and uses LangChain to create an AI agent that can intelligently use tools from both servers

The client demonstrates:

- Connecting to multiple MCP servers with different transport methods
- Using LangChain's ReAct agent pattern
- Making intelligent decisions about which tools to use for different queries

## Example Output

When you run `client.py`, you'll see responses like:

```
********* Maths Response *********
The result of (2+3)*8 is 40.

********* Weather Response *********
The current weather in San Francisco is sunny with a temperature of 25°C.
```

## Dependencies

- **fastmcp**: FastMCP framework for building MCP servers
- **langchain**: LangChain framework for building AI applications
- **langchain-mcp-adapters**: Adapters for integrating MCP with LangChain
- **langchain-openai**: OpenAI integration for LangChain
- **langgraph**: Graph-based AI workflow framework
- **mcp**: Core MCP protocol implementation

## Development

### Adding New Tools

To add new tools to the Math server:

```python
@mcp.tool()
def your_function(param: type) -> return_type:
    """Description of your function."""
    # Your implementation here
    return result
```

### Running Individual Servers

You can test servers independently:

```bash
# Test math server
python mathserver.py

# Test weather server (runs on http://localhost:8000/mcp)
python weather.py
```

## Troubleshooting

### Common Issues

1. **OpenAI API Key Error**: Make sure your `.env` file contains a valid `OPENAI_API_KEY`
2. **Import Errors**: Ensure all dependencies are installed with `uv pip install -r pyproject.toml`
3. **Python Version**: This project requires Python 3.13+

### Virtual Environment Issues

If you encounter issues with the virtual environment:

```bash
# Remove existing environment
rm -rf .venv

# Create new environment
uv venv

# Activate and reinstall
source .venv/bin/activate
uv pip install -r pyproject.toml
```

## License

This project is open source. Please check the license file for more details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
