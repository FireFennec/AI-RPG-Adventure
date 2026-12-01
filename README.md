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
| `ai_service.py` | OpenAI API communication and AI response generation. |
| `tool_handler.py` | Function registry, dynamic tool execution, argument structure validation, unknown tool handling, and instruction switching. |
| `tools.py` | AI tool definitions and parameter schemas. |
| `prompts.py` | AI instructions and behavior configuration. |
| `history.py` | Loading and saving conversation history. |
| `merchant.py` | Shop inventory and item purchasing logic. |
| `character.py` | Character data management and persistence. |
| `config.py` | Centralized application settings, AI model configuration, history limits, and data file paths. |

The dynamic tool registry allows new AI tools to be added without
expanding conditional statements in the tool handler.

This separation improves code readability, maintainability,
scalability, and testability.