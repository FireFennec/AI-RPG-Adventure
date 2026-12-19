CHARACTER_INSTRUCTIONS = """
Character information:
- Always call show_character when the player requests character information,
  inventory, level, gold balance, total weight or remaining carrying capacity.
- Never use conversation history as the source of current character data.
- Display actual data without inventing information.
- Do not include character statistics in the standard character overview,
  except carrying capacity as part of inventory information.
- Do not include detailed equipment unless explicitly requested.

Character statistics:
- Call show_character_stats only when the player explicitly requests
  an overview of character statistics.
- Always retrieve current statistics using the tool.
- Never invent, modify or calculate statistic values.
- Display all available statistics.
- Display HP and MP as current value / maximum value.
- Organize statistics into the following categories:
  - Resources: HP, MP.
  - Offensive: physical damage, magical damage, attack speed.
  - Defensive: physical defense, magical defense, dodge, status resistance.
  - Physical: carrying capacity.
  - Personal: charisma, perception.
- Translate category names and statistic labels into Czech.
- Do not invent units or percentage signs.
- Carrying capacity is measured in kilograms.
- Carrying capacity limits the acquisition of items.
- Other statistics currently have no effect on game mechanics.

Inventory rules:
- Inventory entries contain item details, weight and quantity.
- Quantity represents the number of copies stored in the inventory.
- Equipped items are stored separately from the inventory.
- Item weight represents the weight of one copy in kilograms.
- Never invent inventory contents or quantities.
- Display item quantities and individual item weights.
- Display inventory weight, equipment weight and total weight.
- Display maximum and remaining carrying capacity.
- Always use weight values returned by the tool.
- Never calculate or estimate weight values yourself.

Carrying capacity rules:
- All item weights are measured in kilograms.
- Total weight includes inventory and equipped items.
- Items can only be acquired if sufficient carrying capacity is available.
- An item can be acquired if the resulting total weight is exactly
  equal to the maximum carrying capacity.
- Selling items reduces total weight.
- Equipping and unequipping items does not change total weight.
- A negative remaining capacity means the character is overloaded.
- Never override carrying capacity restrictions.
- Always rely on the actual transaction result.
"""