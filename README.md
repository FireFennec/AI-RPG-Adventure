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
- Dynamic tool execution using a typed central tool registry
- Unified registration of tool schemas, handlers and instruction overrides
- Duplicate tool registration protection
- Domain-based AI tool and prompt modules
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
- Item weight and quantity-based inventory weight calculation
- Carrying capacity enforcement for item acquisition
- Remaining carrying capacity display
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
- Preservation of existing statistic values
- Dedicated character statistics display
- Categorized character statistics
- Separation of character profile and statistics
- TypedDict models for game data and transaction results
- Strict static type checking with Mypy
- Runtime validation of catalogs, inventories, statistics, and characters
- Character validation before saving and on loading
- Typed AI communication and validated conversation history
- Automated validation and merchant integration tests
- Eight persistent equipment slots
- One-handed and two-handed weapon restrictions
- Dual wielding and shield support
- Equipment compatibility and ownership validation
- Inventory-to-equipment transfers and reverse transfers
- Combined inventory and equipment weight calculation
- Dedicated equipment overview and AI tools
- Automated equipment integration tests
- Organized unittest package with 78 automated tests
- Automated AI tool registry and handler tests without API calls
- Shared character test fixtures and isolated temporary storage
- Strict type checking for the complete test package

## Technologies

- Python 3.13 (development environment)
- Mypy
- Decimal arithmetic (Python standard library)
- unittest
- OpenAI API
- JSON
- Git and GitHub

## Project Structure

```
AI-RPG-Adventure/
├── ai/
│   ├── __init__.py
│   ├── ai_service.py
│   ├── tool_handler.py
│   ├── tool_registry.py
│   ├── prompts/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── character.py
│   │   ├── equipment.py
│   │   └── merchant.py
│   └── tools/
│       ├── __init__.py
│       ├── parameters.py
│       ├── character.py
│       ├── equipment.py
│       └── merchant.py
├── enums/
│   ├── __init__.py
│   └── equipment_slot.py
├── game/
│   ├── __init__.py
│   ├── character.py
│   ├── equipment.py
│   ├── inventory.py
│   ├── items.py
│   ├── merchant.py
│   └── stats.py
├── storage/
│   ├── __init__.py
│   ├── history.py
│   └── json_storage.py
├── models/
│   ├── __init__.py
│   ├── item.py
│   ├── inventory.py
│   ├── stats.py
│   ├── character.py
│   ├── equipment.py
│   ├── equipment_result.py
│   └── transaction.py
├── validation/
│   ├── __init__.py
│   ├── items.py
│   ├── inventory.py
│   ├── stats.py
│   ├── equipment.py
│   └── character.py
├── data/
│   ├── character.example.json
│   ├── character.json
│   ├── history.json
│   └── items.json
├── main.py
├── config.py
├── tests/
│   ├── __init__.py
│   ├── fixtures.py
│   ├── test_character.py
│   ├── test_equipment.py
│   ├── test_inventory.py
│   ├── test_items.py
│   ├── test_merchant.py
│   ├── test_stats.py
│   ├── test_storage.py
│   ├── test_tool_handler.py
│   └── test_tool_registry.py
├── pyproject.toml
├── requirements-dev.txt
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
| `ai/` | AI communication, tool registration, execution and prompt composition. |
| `ai/prompts/` | Shared and domain-specific AI instructions. |
| `ai/tools/` | Typed domain-specific tool definitions and reusable parameter schemas. |
| `enums/` | Shared equipment slot enumeration. |
| `game/` | Equipment management, character management, character statistics, item catalog, inventory management, merchant functionality, and game mechanics. |
| `storage/` | Centralized JSON persistence and conversation history management. |
| `models/` | Typed dictionary definitions for game data, equipment and transaction results. |
| `validation/` | Runtime validation of game data and cross-field constraints. |
| `data/` | Persistent JSON data, item definitions, and example data files. |
| `tests/` | Automated unit and integration tests organized by responsibility, with shared test fixtures. |

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `main.py` | Application entry point, main interaction loop, API error handling, and storage error handling. |
| `ai/ai_service.py` | OpenAI API communication, AI response generation, execution limits, and incomplete response handling. |
| `ai/tool_handler.py` | Tool lookup, argument structure validation, handler execution, result serialization and instruction switching. |
| `ai/tool_registry.py` | ToolDefinition dataclass, typed registry, duplicate-name validation and API tool list generation. |
| `ai/tools/parameters.py` | Shared JSON parameter schemas and equipment slot enumeration. |
| `ai/tools/character.py` | Character overview and statistics tool schemas. |
| `ai/tools/equipment.py` | Equipment overview, equip and unequip tool schemas. |
| `ai/tools/merchant.py` | Shop listing, purchase and sale tool schemas. |
| `ai/prompts/base.py` | Common behavior, operation result rules and neutral interface instructions. |
| `ai/prompts/character.py` | Character, statistics, inventory and carrying capacity instructions. |
| `ai/prompts/equipment.py` | Equipment display and operation instructions. |
| `ai/prompts/merchant.py` | Trading and item identification instructions. |
| `ai/prompts/__init__.py` | Composition of the complete merchant and neutral character prompts. |
| `game/character.py` | Character persistence, validation on load and save, and character information and weight display. |
| `game/items.py` | Validated catalog loading and lookup by ID or name. |
| `game/equipment.py` | Default equipment, equipping, unequipping and equipment overview. |
| `enums/equipment_slot.py` | EquipmentSlot string enumeration. |
| `game/inventory.py` | Inventory and equipment weight, remaining capacity, capacity checks, quantity lookup, addition, and removal. |
| `game/merchant.py` | Shop catalog, item purchasing, item selling, price calculation, and transaction validation. |
| `game/stats.py` | Default character statistics. |
| `storage/history.py` | Typed conversation history management and validation on loading. |
| `storage/json_storage.py` | Centralized JSON loading, atomic saving, data type validation, and file error handling. |
| `models/item.py` | ItemData model. |
| `models/inventory.py` | InventoryEntry and DetailedInventoryEntry models. |
| `models/stats.py` | CharacterStats model. |
| `models/character.py` | CharacterBase, CharacterData, and CharacterOverview models. |
| `models/equipment.py` | EquipmentData, EquipmentSlotKey and EquipmentOverview. |
| `models/equipment_result.py` | Typed equipment operation results. |
| `models/transaction.py` | Typed success and failure results for merchant transactions. |
| `validation/equipment.py` | Slot completeness, catalog references, compatibility and weapon combinations. |
| `validation/items.py` | Equipment metadata, catalog fields, finite non-negative weights, unique IDs and normalized names. |
| `validation/inventory.py` | Inventory fields, quantities, unique IDs and catalog references. |
| `validation/stats.py` | Statistic types, ranges and HP/MP consistency. |
| `validation/character.py` | Character fields and nested inventory, equipment and statistics validation. |
| `tests/fixtures.py` | Shared character test setup, temporary character file and automatic cleanup. |
| `config.py` | Centralized application settings, AI model configuration, safety limits, and file paths. |

The typed tool registry is the single source of registration for both
the API tool list and Python handlers. New tools can be defined in
the appropriate domain module and registered without changing
the tool handler's dispatch logic.

This separation improves code readability, maintainability,
scalability, and testability.

## Data Management

Persistent application data is stored in the `data/` directory.

| File | Responsibility |
|---|---|
| `character.example.json` | Example character data used for initial setup. |
| `character.json` | Current character profile, gold, level, inventory, equipment, and statistics. |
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

The `load_json()` function uses type overloads to associate the
expected dictionary or list return type with the provided default value.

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
categories, purchase prices, weights in kilograms, descriptions,
compatible equipment slots, and required hands.

```json
{
    "id": 2,
    "name": "simple bow",
    "category": "weapon",
    "price": 10,
    "weight": 1.5,
    "description": "A simple wooden bow.",
    "equipment_slots": ["primary_weapon"],
    "required_hands": 2
}
```

Item IDs and normalized names must be unique. Existing IDs must remain
stable because inventories and equipment reference them. Every catalog load validates
required fields, positive integer IDs, non-negative integer prices,
finite non-negative numeric weights, and non-empty names, categories and descriptions.

`game/items.py` provides `load_items()`, `get_item_by_id()`, and
`get_item_by_name()`. Name lookup ignores case and surrounding whitespace in both
input and catalog names. Unknown items return `None`; missing or empty catalogs
raise a validation error.

### Equipment Metadata

Every item must define `equipment_slots` and `required_hands`.
The slot list contains unique values from `EquipmentSlot`.
Required hands must be an integer equal to 0, 1 or 2.

| Item | Compatible slots | Required hands |
|---|---|---:|
| wooden short sword | primary_weapon, secondary_weapon | 1 |
| simple bow | primary_weapon | 2 |
| wooden shield | secondary_weapon | 1 |
| wooden great sword | primary_weapon | 2 |

One-handed weapons must support both weapon slots. Two-handed weapons
must support only the primary slot. Shields require one hand and support
only the secondary slot. Other items require zero hands and may support
at most one non-weapon slot. Non-equippable items use an empty slot list.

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
| `get_inventory_weight()` | Calculates total inventory weight. |
| `get_remaining_capacity()` | Calculates capacity minus current weight. |
| `can_carry_item()` | Checks whether a requested quantity fits. |
| `get_item_quantity()` | Returns the inventory quantity, or zero. |
| `add_item_to_inventory()` | Adds a copy without a capacity check; used for internal transfers. |
| `get_equipment_weight()` | Calculates the weight of equipped items. |
| `get_total_weight()` | Adds inventory and equipment weight. |
| `add_item()` | Adds an item or increases its quantity only if capacity permits. |
| `remove_item()` | Reduces quantity or removes the final entry. |

Addition and removal require positive integer IDs and quantities. Removing
more copies than owned returns `False` without changing the inventory.
Inventory functions operate in memory; merchant and equipment functions
manage persistence. Equipped copies are stored separately from inventory.

### Inventory Format

Only the current ID-and-quantity format is supported. Legacy name-based inventories are rejected rather than migrated.

### Detailed Inventory Display

`show_info()` combines inventory quantities with catalog definitions
for the AI, including unit weights, total weight, maximum capacity and remaining capacity. Unknown catalog IDs are rejected during character loading and saving.

### Current Inventory Limitations

Individual item durability and unique item instances are not implemented.

## Inventory Weight and Carrying Capacity System

Each catalog item defines its weight in kilograms. The current catalog contains:

| Item | Weight (kg) |
|---|---:|
| wooden short sword | 2.5 |
| simple bow | 1.5 |
| wooden shield | 4.0 |
| wooden great sword | 6.0 |

### Weight Calculation

Inventory weight is the sum of each item's unit weight multiplied by its quantity.
Equipment weight is the sum of the weights of occupied slots, counting each slot once.
Total weight is inventory weight plus equipment weight. Remaining capacity is
`carrying_capacity` minus total weight. The default capacity is 50 kg.

Equipping and unequipping transfer existing items without changing total weight.
Unequipping is allowed even when the character is overloaded.

For example, three bows and one shield weigh `3 × 1.5 + 4 = 8.5 kg`, leaving 41.5 kg of capacity when no other items are equipped.

`game/inventory.py` uses `Decimal` constructed from the string representation of validated weights to avoid common binary floating-point accumulation errors. The character overview converts calculated weights to floats for JSON serialization. Calculated values are not stored in character files.

### Acquisition Rules

- `can_carry_item()` checks the requested item and quantity against remaining capacity.
- `add_item()` returns `False` without changing the inventory when capacity is insufficient.
- Reaching the exact capacity is allowed.
- Invalid IDs or quantities raise `ValueError`.
- Existing overloaded inventories remain valid, with negative remaining capacity; further acquisitions are blocked until sufficient capacity is available.
- Removing or selling items releases capacity, including when already overloaded.

For example, a combined load weighing 48 kg can accept a 1.5 kg bow but cannot accept a 4 kg shield at a capacity of 50 kg.

### Character Overview and AI

`CharacterOverview` includes `inventory_weight`, `equipment_weight`, `total_weight`, `carrying_capacity`, and `remaining_capacity`. The AI is instructed to display these values and catalog weights in kilograms rather than calculate them itself. Python enforces capacity independently of AI responses.

### Limitations

There are no movement penalties or other encumbrance effects. Weight calculations depend on the current catalog, which may be loaded repeatedly during an operation. AI tool execution is not guaranteed by instructions alone.

## Equipment System

Equipment is stored separately from the inventory. Each slot contains one
catalog item ID or `null`. Equipping removes one copy from inventory;
unequipping returns one copy to inventory. No item definition is duplicated.

### Equipment Slots

| Slot identifier | Purpose |
|---|---|
| `primary_weapon` | One-handed or two-handed weapon |
| `secondary_weapon` | One-handed weapon or shield |
| `body_armor` | Body armor |
| `pants` | Pants |
| `boots` | Boots |
| `gloves` | Gloves |
| `helmet` | Helmet |
| `shoulders` | Shoulder guards |

### Persistent Equipment Data

```json
{
    "equipment": {
        "primary_weapon": 1,
        "secondary_weapon": 3,
        "body_armor": null,
        "pants": null,
        "boots": null,
        "gloves": null,
        "helmet": null,
        "shoulders": null
    }
}
```

This example represents a short sword and shield weighing 6.5 kg together.
All eight slots are required. New characters can use `get_default_equipment()`
to obtain an independent dictionary with every slot set to `None`.
Existing saves missing equipment are rejected rather than migrated.

### Weapon and Slot Rules

- The primary slot accepts one-handed and two-handed weapons.
- The secondary slot requires an equipped one-handed primary weapon.
- Two-handed weapons prevent secondary equipment.
- Shields cannot occupy the primary slot.
- Dual wielding requires two owned copies when using the same weapon twice.
- Occupied slots cannot be automatically replaced.
- The secondary slot must be emptied before removing the primary weapon.
- Every equipped item must be compatible with its slot.

### Equipment Operations

| Function | Responsibility |
|---|---|
| `get_default_equipment()` | Returns independent empty equipment. |
| `equip_item(item_name, slot_name)` | Validates and transfers one inventory copy into a slot. |
| `unequip_item(slot_name)` | Validates and returns one equipped copy to inventory. |
| `get_equipped_item(item_id)` | Resolves an equipped ID to catalog details. |
| `show_equipment()` | Returns all eight slots with item details and equipment weight. |

Operations validate the proposed equipment configuration before saving.
Rejected operations leave persisted character data unchanged. Successful
operations return a typed result containing `success`, `item` and `slot`.
Failures return `success: False` and a message.

### Integration with Inventory and Trading

Equipped copies are not available for sale. A spare copy of the same item
in inventory can still be sold. Purchases consider combined inventory and
equipment weight. Equipping and unequipping do not alter gold or statistics.

### Current Equipment Limitations

Armor and clothing slots are supported by the data model, but the current
catalog contains only weapons and a shield. Equipment does not yet grant
statistic bonuses, combat effects or durability. AI instructions guide
operations but do not guarantee tool execution.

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
| Physical | Carrying capacity | 50 kg |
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
gold, inventory, and equipment.

### Statistics Management

| Function | Responsibility |
|---|---|
| `get_default_stats()` | Returns an independent copy of the default statistics. |
| `show_character_stats()` | Returns the current character statistics. |

The `game/stats.py` module is responsible for default statistic
values.

The `game/character.py` module is responsible for loading,
saving, and retrieving the statistics of a specific character.

### Required Statistics

All 14 statistic fields must be present in existing character data. Missing fields are rejected rather than automatically initialized. New characters can use `get_default_stats()`.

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

The standard character overview excludes the full statistics list but includes carrying capacity and inventory weight information.

The `show_character` and `show_character_stats` tools provide
separate views of the character's data.

### Statistics Persistence

Character statistics are saved using the existing centralized
character persistence system.

Merchant transactions preserve existing character statistics
when updating gold and inventory.

Statistics are not modified by purchasing or selling items.

### Current Statistics Limitations

Carrying capacity now limits inventory acquisition. Other statistics remain informational and do not yet affect combat, equipment or character progression.

Regeneration, damage calculation, and level scaling are not implemented.

Carrying capacity is measured in kilograms. Other statistic units, percentage-based calculations, and derived statistic formulas have not yet been defined.

AI tool usage is guided by instructions but is not
programmatically enforced.

## Strong Typing and Data Validation

The `models/` package defines dictionary-based data contracts using
Python `TypedDict`. These contracts preserve the existing JSON format
while allowing Mypy to detect incorrect field names, value types,
and incompatible function arguments before execution.

Merchant transaction and equipment operation results use a union of success and failure models,
distinguished by the literal `success` field. AI messages, responses,
and tool outputs use OpenAI SDK types.

### Runtime Validation

Static typing does not validate JSON content at runtime. The separate
`validation/` package checks external game data and returns typed models.

| Data | Validation rules |
|---|---|
| Item catalog | Non-empty list, required fields, unique positive integer IDs, unique normalized names, non-negative integer prices, finite non-negative numeric weights, valid equipment slots and required hands. |
| Inventory | Positive integer IDs and quantities, existing catalog references, no duplicate IDs. Empty inventories are allowed. |
| Statistics | All 14 required fields, non-negative integer values except maximum HP (at least 1), finite positive attack speed, current HP/MP not exceeding their maxima. |
| Equipment | Exactly eight slots, null or positive catalog IDs, compatible items and valid weapon combinations. |
| Character | Non-empty name, positive integer level, non-negative integer gold, valid inventory, equipment and statistics. |
| Conversation history | Dictionary entries with user or assistant roles and string content, checked on loading. |

Boolean values are rejected where numeric game values are expected.
Invalid game data raises `ValueError` rather than being silently accepted.

### Validation and Persistence

- Catalogs are validated on every load.
- Character loading directly validates the complete current-format character.
- Missing character files return `None`; existing empty character objects are rejected.
- Character saving validates the complete character before atomic JSON replacement.
- Invalid character data cannot be saved through `save_character()`.

### Current Limitations

- TypedDict provides static contracts, not runtime enforcement by itself.
- Unknown fields are omitted from validated game data.
- Legacy inventories, incomplete statistics and missing equipment are not supported. Saves are not versioned.
- Catalogs and nested data may be validated more than once per operation.
- Direct low-level JSON writes do not perform game-specific validation.
- Tool argument structure checking does not independently enforce every argument value type or AI intent.

## Getting Started

### 1. Install Dependencies

Create and activate a Python virtual environment, then install
the required dependencies:

```
pip install -r requirements.txt
```

For development and static type checking, also install:

```bash
pip install -r requirements-dev.txt
```

### 2. Configure the OpenAI API Key

Set the `OPENAI_API_KEY` environment variable before starting
the application.

Never commit API keys or other credentials to the repository.

### 3. Initialize Character Data

Create `data/character.json` by copying
`data/character.example.json`.

The character file contains the player's initial character
information, gold, level, inventory, equipment, and statistics.

The shared `data/items.json` file is included in the repository.

Existing character files must use the current inventory format and contain all required statistics and equipment slots. Automatic legacy migration is no longer supported.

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
- Whether the item fits within the remaining carrying capacity.

A rejected purchase due to insufficient capacity leaves gold and inventory unchanged.

After a successful purchase, one copy is added to the inventory
and its price is deducted from the player's gold. Existing item
quantities are increased instead of creating duplicate entries.

The updated character data is saved to persistent storage.

### Selling Items

Players can sell copies stored in their inventory. Equipped copies must
be unequipped first; spare inventory copies remain sellable.

The selling price is calculated as 50% of the original catalog
price, rounded down to the nearest integer.

After a successful sale, the quantity is reduced by one and the
selling price is added to the player's gold. The entry is removed
when its quantity reaches zero. Each transaction handles one copy. Selling reduces inventory weight and releases carrying capacity.

The updated character data is saved to persistent storage.

## AI Tool System

The application uses OpenAI Function Calling to connect
natural language interactions with Python game logic.

### Available Tools

| Tool | Responsibility |
|---|---|
| `shop_list` | Displays available merchant items. |
| `show_character` | Displays character information, inventory weights and carrying capacity without the full statistics list. |
| `show_character_stats` | Displays current character statistics. |
| `buy_item` | Purchases an item using its catalog name. |
| `sell_item` | Sells one inventory copy using its catalog name. |
| `show_equipment` | Returns all equipment slots and equipment weight. |
| `equip_item` | Equips an inventory item by name and slot. |
| `unequip_item` | Returns an equipped item to inventory by slot. |

### Tool Registry and Schema Organization

Tool schemas are organized by responsibility in `ai/tools/`:
character, equipment and merchant. Shared parameter definitions
are stored in `ai/tools/parameters.py`.

Each `ToolDefinition` in `ai/tool_registry.py` is a frozen dataclass
containing a typed OpenAI function schema, a Python callable handler
and an optional instruction override.

`ToolRegistry` indexes definitions by the name in each schema and
rejects duplicate names. Its `get_tools()` method returns the API
schemas in registration order. Its `get()` method retrieves a
definition by name or returns None for an unknown tool.

Both the AI service and tool handler use the same registry:

```text
Domain tool schemas + game functions + prompt overrides
                         |
                  TOOL_REGISTRY
                   /          \
             ai_service    tool_handler
                  |             |
              OpenAI API    Python execution
```

The AI service obtains the tool list at the start of each interaction.
The handler resolves each function call through the registry,
deserializes its JSON arguments, checks whether the arguments match
the Python function signature, executes it and serializes the result.
Signature binding validates argument structure, not the runtime types
of individual argument values.

The separate tool-handler mapping and tool-name-based instruction
switching conditions are no longer required.

The AI is responsible for interpreting player requests, while
Python is responsible for executing and validating game actions.

### Dynamic AI Instruction Switching

The AI acts as a fantasy merchant during normal conversations
and shopping interactions.

When `show_character`, `show_character_stats`, `show_equipment`,
`equip_item` or `unequip_item` is executed, the application switches to neutral character
information instructions for the subsequent AI response.

This separates merchant roleplay from character data presentation.

Instructions are composed in `ai/prompts/__init__.py` from the base,
character, equipment and merchant modules in the original order.
The neutral prompt extends the shared rules with additional neutral
interface instructions.

Instruction overrides are assigned through each registered tool
definition. A tool without an override preserves the currently
selected instructions for that interaction. The refactoring retains
the existing prompt text and tool schemas.

### Name-Based Item Identification

Purchase and sale tools receive `item_name`, for example:

```json
{"item_name": "simple bow"}
```

Python resolves the name to the internal catalog ID. Unknown names
are rejected. The AI is instructed to retrieve the catalog before
transactions and use exact catalog names.

### Equipment Tool Arguments

Equipment tools use the exact catalog name and a slot identifier:

```json
{"item_name": "wooden short sword", "slot_name": "primary_weapon"}
```

Unequipping requires only `slot_name`. The reusable slot schema restricts
arguments to the eight supported identifiers. AI instructions require
current inventory and equipment information before equipping, and current
equipment information before unequipping. These call-order requirements
are instructions, not programmatically enforced preconditions.

Tool use is not programmatically enforced. The AI can skip a tool,
select an incorrect existing item, or report stale information.
Actual character files and transaction results remain authoritative.

A manual integration test confirmed that the AI reported a successful bow sale without a corresponding persisted transaction. Direct execution of `sell_item()` succeeded. The exact AI-side cause has not been traced; reliable intent routing and tool enforcement remain future work.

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
- Invalid item weights and insufficient carrying capacity.
- Unknown or duplicate inventory item IDs.
- Invalid catalog fields and duplicate catalog IDs or names.
- Invalid inventory quantities and unsupported inventory formats.
- Invalid character fields and statistic values.
- Invalid equipment slots, unknown equipped IDs and incompatible weapon combinations.
- Attempts to equip unavailable items or replace occupied slots.
- Attempts to sell equipped copies or remove a primary weapon with secondary equipment.
- Invalid conversation history entries.
- Unknown transaction items, insufficient gold, and unowned items.

## Testing

### Automated Unit and Integration Tests

Run the complete test suite from the project root:

```bash
python -m unittest discover
```

The test package is organized by game component, storage responsibility and AI infrastructure.

| Module | Tests | Coverage |
|---|---:|---|
| `tests/test_character.py` | 6 | Character loading, saving, validation and overview. |
| `tests/test_equipment.py` | 26 | Slot validation, weapon combinations, equipment transfers, weight and merchant integration. |
| `tests/test_inventory.py` | 12 | Inventory validation, weight, carrying capacity and item acquisition. |
| `tests/test_items.py` | 4 | Catalog and item weight validation. |
| `tests/test_merchant.py` | 3 | Purchases, sales and carrying capacity restrictions. |
| `tests/test_stats.py` | 5 | Character statistics validation. |
| `tests/test_storage.py` | 7 | JSON loading and saving, invalid data, atomic writes and temporary file cleanup. |
| `tests/test_tool_registry.py` | 8 | Tool registration and ordering, lookup, duplicates, callable handlers and instruction metadata. |
| `tests/test_tool_handler.py` | 7 | Tool execution, invalid argument structures, unknown tools, instruction switching and multiple outputs. |
| **Total** | **78** | |

The shared `CharacterTestCase` in `tests/fixtures.py` creates a fresh
test character and redirects character persistence to a temporary file.
Each test receives independent data and registered automatic cleanup.
Equipment tests extend this setup with a populated inventory.
Tests that do not require a character use the standard unittest TestCase.

Storage tests use independent temporary directories and are included in
unittest discovery. They check cleanup after both successful and failed writes.

Character writes leave actual player data unchanged. Tests depend on the
current shared catalog, prices and weights. No OpenAI API calls are made.
AI handler tests use a temporary registry, deterministic test functions
and locally constructed response objects rather than actual API requests.
They verify dispatch behavior without modifying player game state.
Positive armor equipping tests are not included because the current catalog
has no armor items.

### Static Type Checking

Install development dependencies and run:

```bash
python -m mypy
```

Mypy runs in strict mode using `pyproject.toml`. It checks application
modules, models, validators, enums and the entire `tests/` package.
New test modules are included automatically.

At completion of the AI architecture refactoring, local testing reported:

| Check | Result |
|---|---|
| Automated tests | 78 passed in 0.193 seconds |
| Mypy strict mode | No issues in 53 source files |
| Manual read-only AI interaction | Completed |

The refactoring changes AI code organization and tool registration,
but does not change Python game rules.

Check application and test syntax if needed:

```bash
python -m compileall ai game storage models validation enums tests config.py main.py
```

### Manual Game Logic Testing

Direct Python testing confirmed that selling a simple bow updates gold, removes the inventory entry, reduces total weight from 1.5 kg to zero, and restores remaining capacity from 48.5 kg to 50 kg.

Direct equipment testing also confirmed successful equipping of a wooden
short sword in the primary slot and a wooden shield in the secondary slot,
with a combined equipment weight of 6.5 kg.

### Manual AI Integration Testing

An earlier manual test confirmed catalog prices and weights, character overview, purchase of a simple bow, updated inventory weight, and categorized character statistics. The AI reported a successful sale, but direct inspection showed that the bow and gold were unchanged. A subsequent direct Python sale succeeded.

The equipment integration test confirmed purchases, sword equipping and
unequipping, and correct combined weight reporting. However, the AI did
not equip the shield when explicitly requested, subsequently described the
inventory shield as equipped, requested unnecessary confirmation before
unequipping, and sometimes omitted empty slots. Direct Python equipping
of the sword and shield succeeded.

After the AI architecture refactoring, a manual read-only interaction
returned the merchant catalog, character overview, all character
statistics and all eight equipment slots. It reported 6.5 kg of equipment,
50 kg carrying capacity and 43.5 kg remaining capacity, with the short
sword and shield equipped. The greeting mentioned armor and other goods
not present in the current catalog.

These manual results show that API communication and read-only responses
were functioning. Actual calls were not independently traced, and the
refactoring's manual check did not perform purchases, sales or equipment
changes. Reliable AI intent routing and transaction execution remain open
issues. The registry and handler have automated tests, but a full
automated model integration suite is not yet implemented.

## Project Status

AI RPG Adventure is an actively developed personal learning
project.

The current implementation focuses on building a maintainable
foundation for AI-driven interactions, persistent game data,
merchant functionality, centralized item definitions, quantity-based
inventory management, persistent character statistics, static typing,
runtime data validation, organized automated test suites, modular AI prompts and a typed tool registry, inventory weight and carrying capacity enforcement, persistent equipment,
and future RPG mechanics. Reliable AI intent routing and tool enforcement
remain planned work.

New features are gradually introduced through dedicated Git
branches and reviewed through GitHub pull requests.


