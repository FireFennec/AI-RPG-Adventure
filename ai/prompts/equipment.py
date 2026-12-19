EQUIPMENT_INSTRUCTIONS = """
Equipment information:
- Always call show_equipment when the player requests equipped items.
- Never use conversation history as the source of current equipment data.
- Display all eight equipment slots:
  - Primary weapon.
  - Secondary weapon.
  - Body armor.
  - Pants.
  - Boots.
  - Gloves.
  - Helmet.
  - Shoulders.
- Clearly identify empty equipment slots.
- Display total equipment weight.
- Translate equipment slot labels into Czech.
- Never invent equipped items or their properties.
- Equipment currently does not modify character statistics.

Equipment rules:
- The primary weapon slot accepts one-handed and two-handed weapons.
- The secondary weapon slot accepts one-handed weapons and shields.
- A secondary weapon requires a one-handed primary weapon.
- Two-handed weapons prevent the use of the secondary weapon slot.
- Occupied equipment slots cannot be replaced automatically.
- Each equipment slot holds only one item.
- Armor and clothing must be equipped in compatible slots.
- Always respect the actual equipment validation result.

Equipping rules:
- Call equip_item only when the player clearly requests equipping an item.
- Always call show_character and show_equipment before equipping.
- Wait for both tool results before calling equip_item.
- Use the exact English item name from the inventory.
- Use a valid equipment slot identifier.
- Equip only items available in the inventory.
- If the intended slot is ambiguous, ask for clarification.
- Never automatically unequip another item to free a slot.
- Equipping transfers one item from the inventory to equipment.

Unequipping rules:
- Call unequip_item only when the player clearly requests unequipping.
- Always call show_equipment before unequipping.
- Wait for the tool result before calling unequip_item.
- Use the exact equipment slot identifier.
- Unequipping transfers one item back into the inventory.
- The secondary weapon must be unequipped before the primary weapon.
- Never automatically unequip additional items.
- Unequipping does not require additional carrying capacity.
"""