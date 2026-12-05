# AI RPG Adventure

## About the Project

AI RPG Adventure is a personal learning project built with Python
and the OpenAI API. Its goal is to gradually develop an AI-powered
interactive RPG with persistent character progression, dynamic NPCs,
and increasingly complex game mechanics.

The project combines AI-generated interactions with traditional
game logic handled by Python.

## Current Features

- AI-powered fantasy merchant
- Natural language interactions
- OpenAI Function Calling
- Multiple tool calls within a single interaction
- Dynamic tool execution using a function registry
- Reusable tool parameter schemas
- Tool argument structure validation
- Unknown tool handling
- Configurable AI tool execution limits
- Configurable output token limits
- Incomplete AI response handling
- User notifications when AI processing limits are reached
- Character profile and inventory
- Item purchasing and selling
- Automatic selling price calculation
- Item ownership validation
- Gold and inventory management
- Persistent character data using JSON
- Persistent conversation history
- Dynamic AI instruction switching
- Centralized character data management
- Standardized transaction results
- Package-based application architecture
- Centralized file path management using pathlib
- Separation of application logic and persistent data
- Basic API error handling
- Centralized application configuration

## Technologies

- Python
- OpenAI API
- JSON
- Git and GitHub

## Project Structure

```
AI-RPG-Adventure/
├── ai/
│   ├── __init__.py
│   ├── ai_service.py
│   ├── prompts.py
│   ├── tool_handler.py
│   └── tools.py
├── game/
│   ├── __init__.py
│   ├── character.py
│   └── merchant.py
├── storage/
│   ├── __init__.py
│   └── history.py
├── data/
│   ├── character.example.json
│   ├── character.json
│   └── history.json
├── main.py
├── config.py
├── requirements.txt
├── .gitignore
└── README.md
```

The `character.json` and `history.json` files contain local player
data and are excluded from version control.

## Application Architecture

The application follows a modular, package-based architecture that
separates AI communication, game logic, data persistence, and
application configuration.

### Package Responsibilities

| Package | Responsibility |
|---|---|
| `ai/` | AI communication, tool definitions, tool execution, and AI instructions. |
| `game/` | Character management, merchant functionality, and game mechanics. |
| `storage/` | Conversation history persistence. |
| `data/` | Persistent JSON data and example data files. |

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `main.py` | Application entry point, main interaction loop, and basic API error handling. |
| `ai/ai_service.py` | OpenAI API communication, AI response generation, execution limits, and incomplete response handling. |
| `ai/tool_handler.py` | Function registry, dynamic tool execution, argument structure validation, unknown tool handling, and instruction switching. |
| `ai/tools.py` | Typed AI tool definitions and reusable parameter schemas. |
| `ai/prompts.py` | AI instructions and behavior configuration. |
| `game/character.py` | Character data management and persistence. |
| `game/merchant.py` | Shop catalog, item purchasing, item selling, price calculation, and transaction validation. |
| `storage/history.py` | Loading and saving conversation history. |
| `config.py` | Centralized application settings, AI model configuration, safety limits, and file paths. |

The dynamic tool registry allows new AI tools to be added without
expanding conditional statements in the tool handler.

This separation improves code readability, maintainability,
scalability, and testability.

## Data Management

Persistent application data is stored in the `data/` directory.

| File | Responsibility |
|---|---|
| `character.example.json` | Example character data used for initial setup. |
| `character.json` | Current character profile, gold, level, and inventory. |
| `history.json` | Persistent conversation history. |

File paths are centrally defined in `config.py` using Python's
`pathlib` module.

Paths are resolved relative to the project directory rather than
the current working directory.

## Getting Started

### 1. Install Dependencies

Create and activate a Python virtual environment, then install
the required dependencies:

```
pip install -r requirements.txt
```

### 2. Configure the OpenAI API Key

Set the `OPENAI_API_KEY` environment variable before starting
the application.

Never commit API keys or other credentials to the repository.

### 3. Initialize Character Data

Create `data/character.json` by