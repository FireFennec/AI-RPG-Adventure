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
- Tool argument structure validation
- Unknown tool handling
- Configurable AI tool execution limits
- Configurable output token limits
- Incomplete AI response handling
- User notifications when AI processing limits are reached
- Character profile and inventory
- Item purchasing and gold management
- Persistent character data using JSON
- Persistent conversation history
- Dynamic AI instruction switching
- Centralized character data management
- Standardized purchase results
- Modular application architecture
- Basic API error handling
- Centralized application configuration

## Technologies

- Python
- OpenAI API
- JSON
- Git and GitHub

## Project Structure

    AI-RPG-Adventure/
    ├── ai.py
    ├── ai_service.py
    ├── tool_handler.py
    ├── tools.py
    ├── prompts.py
    ├── config.py
    ├── history.py
    ├── merchant.py
    ├── character.py
    ├── character.example.json
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## Application Architecture

The application follows a modular architecture that separates
AI communication, tool execution, data persistence, and game logic
into independent modules.

| Module | Responsibility |
|---|---|
| `ai.py` | Application entry point, main interaction loop, and basic API error handling. |
| `ai_service.py` | OpenAI API communication, AI response generation, execution limits, and incomplete response handling. |
| `tool_handler.py` | Function registry, dynamic tool execution, argument structure validation, unknown tool handling, and instruction switching. |
| `tools.py` | AI tool definitions and parameter schemas. |
| `prompts.py` | AI instructions and behavior configuration. |
| `history.py` | Loading and saving conversation history. |
| `merchant.py` | Shop inventory and item purchasing logic. |
| `character.py` | Character data management and persistence. |
| `config.py` | Centralized application settings, AI model configuration, history limits, safety limits, and data file paths. |

The dynamic tool registry allows new AI tools to be added without
expanding conditional statements in the tool handler.

This separation improves code readability, maintainability,
scalability, and testability.

## AI Safety Limits

The application implements configurable safety limits to prevent
uncontrolled tool execution loops and excessive output token consumption.

| Configuration | Default Value | Description |
|---|---:|---|
| `MAX_TOOL_ROUNDS` | 5 | Maximum number of tool execution rounds per user interaction. |
| `MAX_OUTPUT_TOKENS` | 500 | Maximum number of output tokens per API call. |

The application also detects incomplete AI responses and informs
the user when processing limits are reached.

These limits improve application reliability, reduce unnecessary
API consumption, and make AI behavior more predictable.

All safety limits are centrally managed in `config.py`.

Previously completed game actions remain preserved when processing
is terminated. These limits do not guarantee a fixed financial cost
or prevent duplicate game actions.