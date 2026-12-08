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
- Centralized item catalog
- Item lookup by ID and case-insensitive name
- Quantity-based inventory and automatic item stacking
- Automatic legacy inventory migration
- Detailed inventory display
- Name-based AI transaction arguments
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
- Centralized JSON storage
- Atomic JSON file writing
- JSON data type validation
- JSON file error handling
- Temporary file cleanup
- Protection against incomplete JSON file writes
- Persistent character statistics
- Centralized default statistic values
- Automatic legacy character statistics migration
- Preservation of existing statistic values
- Dedicated character statistics display
- Categorized character statistics
- Separation of character profile and statistics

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
│   ├── inventory.py
│   ├── items.py
│   ├── merchant.py
│   └── stats.py
├── storage/
│   ├── __init__.py
│   ├── history.py
│   └── json_storage.py
├── data/
│   ├── character.example.json
│   ├── character.json
│   ├── history.json
│   └── items.json
├── main.py
├── config.py
├── test_storage.py
├── requirements.txt
├── .gitignore
└── README.md
```

The `character.json` and `history.json` files contain local player
data and are excluded from version control.

The shared `items.json` catalog is included in version control.

## Application Architecture

The application follows a modular, package-based architecture that
separates AI communication, game logic, data persistence, and
application configuration.

### Package Responsibilities

| Package | Responsibility |
|---|---|
| `ai/` | AI communication, tool definitions, tool execution, and AI instructions. |
| `game/` | Character management, character statistics, item catalog, inventory management, merchant functionality, and game mechanics. |
| `storage/` | Centralized JSON persistence and conversation history management. |
| `data/` | Persistent JSON data, item definitions, and example data files. |

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `main.py` | Application entry point, main interaction loop, API error handling, and storage error handling. |
| `ai/ai_service.py` | OpenAI API communication, AI response generation, execution limits, and incomplete response handling. |
| `ai/tool_handler.py` | Function registry, dynamic tool execution, argument structure validation, unknown tool handling, and instruction switching. |
| `ai/tools.py` | Typed AI tool definitions and reusable parameter schemas. |
| `ai/prompts.py` | AI instructions and behavior configuration. |
| `game/character.py` | Character persistence, inventory and statistics migration, character profile and statistics display. |
| `game/items.py` | Catalog loading and lookup by ID or name. |
| `game/inventory.py` | Inventory migration, quantity lookup, addition, and removal. |
| `game/merchant.py` | Shop catalog, item purchasing, item selling, price calculation, and transaction validation. |
| `game/stats.py` | Default character statistics and automatic statistics migration. |
| `storage/history.py` | Conversation history management using centralized JSON storage. |
| `storage/json_storage.py` | Centralized JSON loading, atomic saving, data type validation, and file error handling. |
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
| `character.json` | Current character profile, gold, level, inventory, and statistics. |
| `history.json` | Persistent conversation history. |
| `items.json` | Shared item catalog. |

File paths are centrally defined in `config.py` using Python's
`pathlib` module.

Paths are resolved relative to the project directory rather than
the current working directory.

### Centralized JSON Storage

All persistent JSON data is loaded and saved through
the `storage/json_storage.py` module.

The storage module provides:

- Shared JSON loading and saving functions.
- Default values for missing files.
- Top-level JSON data type validation.
- Invalid JSON detection.
- Atomic file replacement.
- Temporary file cleanup.
- File error handling.

The `load_json()` function uses a generic type variable to associate
the expected return type with the provided default value.

Character data is loaded as a dictionary, while conversation
history and the item catalog are loaded as lists.

The storage module is responsible for file operations and does not
contain character-specific or conversation-specific business logic.

### Atomic File Writing

Data is first written to a temporary file in the same directory
as the destination file.

After the temporary file has been successfully written and closed,
it replaces the original file.

This protects existing data against incomplete writes.

Temporary files are cleaned up after the operation whenever
possible.

### Storage Error Handling

The application handles the following storage-related situations:

| Situation | Application Behavior |
|---|---|
| Missing JSON file | Returns the provided default value. |
| Invalid JSON content | Raises a validation error. |
| Unexpected top-level data type | Raises a validation error. |
| File access error | Raises a file operation error. |
| Failed file replacement | Reports the error without intentionally overwriting the original data. |

Invalid or corrupted JSON files are not automatically overwritten
with default values.

When a storage error reaches the main application loop, the
application displays an error message and terminates to prevent
further operations with potentially inconsistent data.

Atomic file writing does not provide automatic backups, concurrent
write protection, or transaction rollback across multiple files.

## Centralized Item Catalog

The shared catalog in `data/items.json` defines item IDs, names,
categories, purchase prices, and descriptions.

```json
{
    "id": 2,
    "name": "simple bow",
    "category": "weapon",
    "price": 10,
    "description": "A simple wooden bow."
}
```

Item IDs and names should be unique. Existing IDs must remain stable
because inventories reference them. Full catalog schema and uniqueness
validation are not yet implemented.

`game/items.py` provides `load_items()`, `get_item_by_id()`, and
`get_item_by_name()`. Name lookup ignores case and surrounding input
whitespace. Unknown items return `None`; missing or empty catalogs
raise a validation error.

## Inventory Management

Inventories store item IDs and quantities instead of repeated names:

```json
{
    "inventory": [
        {"item_id": 2, "quantity": 3},
        {"item_id": 3, "quantity": 1}
    ]
}
```

This represents three simple bows and one wooden shield.
Item definitions are not duplicated in character files.

| Function | Responsibility |
|---|---|
| `migrate_inventory()` | Converts legacy entries and combines duplicates. |
| `get_item_quantity()` | Returns the owned quantity, or zero. |
| `add_item()` | Adds an item or increases its quantity. |
| `remove_item()` | Reduces quantity or removes the final entry. |

Addition and removal require positive integer quantities. Removing
more copies than owned returns `False` without changing the inventory.
Inventory functions operate in memory; merchant functions manage gold
and persistence.

### Automatic Inventory Migration

Legacy inventories such as `["simple bow", "simple bow"]` are converted
into `[{"item_id": 2, "quantity": 2}]` when character data is loaded.
Already migrated entries are supported, and repeated migration does not
increase quantities. Unknown legacy names raise a validation error.
The migrated format is persisted on the next successful character save.

### Detailed Inventory Display

`show_info()` combines inventory quantities with catalog definitions
for the AI. Unknown catalog IDs raise a validation error when detailed
information is requested.

### Current Inventory Limitations

Equipment slots, individual item durability, unique item instances,
and inventory capacity limits are not implemented. Full validation of
catalog entries and inventory references is not implemented.

## Character Statistics System

Characters have persistent statistics stored in their character
JSON files.

Default statistic values are centrally defined in `game/stats.py`.

The system contains 12 character statistics represented by 14
individual data fields, including separate maximum and current
values for HP and MP.

### Available Statistics

| Category | Statistic | Default Value |
|---|---|---:|
| Resources | Maximum HP | 100 |
| Resources | Current HP | 100 |
| Resources | Maximum MP | 50 |
| Resources | Current MP | 50 |
| Offensive | Physical damage | 10 |
| Offensive | Magical damage | 10 |
| Offensive | Attack speed | 1.0 |
| Defensive | Physical defense | 5 |
| Defensive | Magical defense | 5 |
| Defensive | Dodge | 5 |
| Defensive | Status resistance | 5 |
| Physical | Carrying capacity | 50 |
| Personal | Charisma | 10 |
| Personal | Perception | 10 |

### Character Statistics Data Structure

Statistics are stored in a dedicated `stats` dictionary within
the character data.

```json
{
    "stats": {
        "max_hp": 100,
        "current_hp": 100,
        "max_mp": 50,
        "current_mp": 50,
        "physical_damage": 10,
        "magical_damage": 10,
        "attack_speed": 1.0,
        "physical_defense": 5,
        "magical_defense": 5,
        "dodge": 5,
        "status_resistance": 5,
        "carrying_capacity": 50,
        "charisma": 10,
        "perception": 10
    }
}
```

Statistics are stored alongside the character's name, level,
gold, and inventory.

### Statistics Management

| Function | Responsibility |
|---|---|
| `get_default_stats()` | Returns an independent copy of the default statistics. |
| `migrate_stats()` | Adds missing statistics while preserving existing values. |
| `show_character_stats()` | Returns the current character statistics. |

The `game/stats.py` module is responsible for default statistic
values and statistics migration.

The `game/character.py` module is responsible for loading,
saving, and retrieving the statistics of a specific character.

### Automatic Statistics Migration

Existing characters receive missing statistics automatically
when their data is loaded.

The migration process supports:

- Characters without an existing statistics dictionary.
- Characters with partially defined statistics.
- Characters with already initialized statistics.
- Future additions to the default statistics dictionary.

Existing statistic values are preserved during migration.

Invalid statistics data structures raise a validation error.

Migrated statistics are initially available in memory and are
persisted on the next successful character save.

### Character Statistics Display

The AI is instructed to use the dedicated `show_character_stats`
tool when the player explicitly requests a character statistics
overview.

Statistics are displayed in categorized groups using a neutral
game interface.

The available categories are:

- Resources.
- Offensive statistics.
- Defensive statistics.
- Physical attributes.
- Personal attributes.

HP and MP are displayed using their current and maximum values.

The standard character overview does not include statistics.

The `show_character` and `show_character_stats` tools provide
separate views of the character's data.

### Statistics Persistence

Character statistics are saved using the existing centralized
character persistence system.

Merchant transactions preserve existing character statistics
when updating gold and inventory.

Statistics are not modified by purchasing or selling items.

### Current Statistics Limitations

Statistics are currently informational only.

They do not affect combat, equipment, inventory capacity,
character progression, or other game mechanics.

Individual statistic value validation, regeneration,
damage calculation, and level scaling are not implemented.

Statistic units, percentage-based calculations, and derived
statistic formulas have not yet been defined.

AI tool usage is guided by instructions but is not
programmatically enforced.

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

Create `data/character.json` by copying
`data/character.example.json`.

The character file contains the player's initial character
information, gold, level, inventory, and statistics.

The shared `data/items.json` file is included in the repository.

Existing legacy character inventories are migrated automatically,
and missing character statistics are initialized during loading.

Migrated character data is persisted on the next successful
character save.

The `data/history.json` file is created automatically when
conversation history is first successfully saved.

### 4. Run the Application

Start the application from the project directory:

```
python main.py
```

Enter a message to interact with the AI.

Type `quit` to exit the application.

## Merchant System

The merchant system allows players to interact with a fantasy
merchant using natural language.

Available operations include:

- Viewing available items.
- Purchasing items.
- Selling owned items.
- Viewing character information.
- Checking available gold and inventory.

The merchant reads item definitions from the centralized catalog.

Item prices and transaction rules are controlled by Python
rather than generated by the AI.

### Purchasing Items

When purchasing an item, the application validates:

- Whether the item exists.
- Whether character data is available.
- Whether the player has enough gold.

After a successful purchase, one copy is added to the inventory
and its price is deducted from the player's gold. Existing item
quantities are increased instead of creating duplicate entries.

The updated character data is saved to persistent storage.

### Selling Items

Players can sell items they currently own.

The selling price is calculated as 50% of the original catalog
price, rounded down to the nearest integer.

After a successful sale, the quantity is reduced by one and the
selling price is added to the player's gold. The entry is removed
when its quantity reaches zero. Each transaction handles one copy.

The updated character data is saved to persistent storage.

## AI Tool System

The application uses OpenAI Function Calling to connect
natural language interactions with Python game logic.

### Available Tools

| Tool | Responsibility |
|---|---|
| `shop_list` | Displays available merchant items. |
| `show_character` | Displays current character information without statistics. |
| `show_character_stats` | Displays current character statistics. |
| `buy_item` | Purchases an item using its catalog name. |
| `sell_item` | Sells an owned item using its catalog name. |

Tool definitions are stored in `ai/tools.py`.

Tool execution is managed by `ai/tool_handler.py` using
a centralized function registry.

The AI is responsible for interpreting player requests, while
Python is responsible for executing and validating game actions.

### Dynamic AI Instruction Switching

The AI acts as a fantasy merchant during normal conversations
and shopping interactions.

When the `show_character` or `show_character_stats` tool is
executed, the application switches to neutral character
information instructions for the subsequent AI response.

This separates merchant roleplay from character data presentation.

### Name-Based Item Identification

Purchase and sale tools receive `item_name`, for example:

```json
{"item_name": "simple bow"}
```

Python resolves the name to the internal catalog ID. Unknown names
are rejected. The AI is instructed to retrieve the catalog before
transactions and use exact catalog names.

Tool use is not programmatically enforced. The AI can skip a tool,
select an incorrect existing item, or report stale information.
Actual character files and transaction results remain authoritative.

## Application Configuration

Application settings are centralized in `config.py`.

| Setting | Default Value | Responsibility |
|---|---|---|
| `AI_MODEL` | `gpt-4.1-mini` | OpenAI model used by the application. |
| `MAX_HISTORY_MESSAGES` | `10` | Maximum number of recent history messages sent in the initial API request. |
| `MAX_TOOL_ROUNDS` | `5` | Maximum number of tool execution rounds per interaction. |
| `MAX_OUTPUT_TOKENS` | `500` | Maximum number of output tokens per API response. |

File paths are also managed in `config.py` using `pathlib`, including
`ITEMS_FILE` for the shared catalog.

## AI Safety Limits

The application implements configurable limits to prevent
uncontrolled AI processing and excessive tool execution.

### Tool Execution Limit

The maximum number of tool execution rounds is controlled
by `MAX_TOOL_ROUNDS`.

A single round may contain multiple tool calls.

When the configured limit is reached, the application stops
further tool execution and informs the player.

Previously completed game actions remain saved.

### Output Token Limit

The maximum number of output tokens per API response is
controlled by `MAX_OUTPUT_TOKENS`.

If an AI response is incomplete because the output token limit
has been reached, the application informs the player and stops
processing that response.

### Conversation History Limit

The application stores conversation history locally but sends
only the configured number of recent history messages in the
initial API request.

This helps reduce unnecessary input token usage.

## Error Handling

The application currently handles:

- Invalid OpenAI API credentials.
- OpenAI API rate limits.
- Unknown AI tools.
- Invalid tool argument structures.
- Incomplete AI responses.
- AI tool execution limits.
- Invalid JSON files.
- Unexpected JSON data types.
- JSON file reading errors.
- JSON file writing errors.
- Missing or empty item catalogs.
- Unknown legacy item names and invalid migration entries.
- Unknown item IDs during detailed inventory display.
- Invalid inventory quantities.
- Invalid character statistics data structure.
- Unknown transaction items, insufficient gold, and unowned items.

## Testing

Run the existing JSON storage checks:

```bash
python test_storage.py
```

Check application syntax:

```bash
python -m compileall ai game storage config.py main.py
```

### Manual Game Logic Testing

The following functionality has been checked manually:

- Item catalog loading.
- Item lookup by ID and name.
- Legacy inventory migration.
- Inventory quantity management.
- Item purchasing and selling.
- Default character statistics initialization.
- Migration of missing character statistics.
- Preservation of existing statistic values.
- Loading complete character data.
- Separate character statistics retrieval.
- Standard character overview without statistics.
- Character statistics tool registration.
- Character statistics persistence.
- Preservation of statistics during merchant transactions.

### Manual AI Integration Testing

The following AI interactions have been checked manually:

- Displaying character statistics.
- Displaying standard character information.
- Displaying the merchant catalog.
- Purchasing an item.
- Selling an item.
- Displaying unchanged statistics after purchasing an item.
- Verifying the final character profile and persistent data.

The observed responses and final character data matched the
expected game state.

AI instruction compliance is not guaranteed. Individual tool
calls were not independently traced during these integration
checks.

A comprehensive automated suite for game mechanics and AI
interactions is not yet implemented.

## Project Status

AI RPG Adventure is an actively developed personal learning
project.

The current implementation focuses on building a maintainable
foundation for AI-driven interactions, persistent game data,
merchant functionality, centralized item definitions, quantity-based
inventory management, persistent character statistics, and future
RPG mechanics.

New features are gradually introduced through dedicated Git
branches and reviewed through GitHub pull requests.