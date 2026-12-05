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
| `tools.py` | Typed AI tool definitions and reusable parameter schemas. |
| `prompts.py` | AI instructions and behavior configuration. |
| `history.py` | Loading and saving conversation history. |
| `merchant.py` | Shop catalog, item purchasing, item selling, price calculation, and transaction validation. |
| `character.py` | Character data management and persistence. |
| `config.py` | Centralized application settings, AI model configuration, history limits, safety limits, and data file paths. |

The dynamic tool registry allows new AI tools to be added without
expanding conditional statements in the tool handler.

This separation improves code readability, maintainability,
scalability, and testability.

## Merchant System

The merchant system allows players to purchase and sell items
through natural language interactions with the AI.

### Available Tools

| Tool | Description |
|---|---|
| `shop_list` | Displays the available items in the merchant's shop. |
| `show_character` | Displays character information, gold, and inventory. |
| `buy_item` | Purchases an item using its catalog ID. |
| `sell_item` | Sells one owned item using its catalog ID. |

### Trading Rules

- Players must have enough gold to purchase an item.
- Players can only sell items they own.
- Items must exist in the shop catalog.
- The selling price is 50% of the catalog price, rounded down.
- Each selling tool call removes one item from the inventory.
- Successful transactions update and persist the character's gold and inventory.
- Failed transactions return a standardized error result.

All transaction validation and price calculations are handled
by Python rather than the AI model.

The AI is instructed to execute transactions only when the player
clearly requests a purchase or sale.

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