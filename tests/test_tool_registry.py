from unittest import TestCase

from ai.prompts import character_instructions
from ai.tool_registry import (
    TOOL_REGISTRY,
    ToolDefinition,
    ToolRegistry
)
from ai.tools.merchant import SHOP_LIST_TOOL

from game.merchant import shop_list


class ToolRegistryTests(TestCase):

    def test_registered_tools(self) -> None:
        names = [
            tool["name"]
            for tool in TOOL_REGISTRY.get_tools()
        ]

        self.assertEqual(names, [
            "shop_list",
            "show_character",
            "show_character_stats",
            "buy_item",
            "sell_item",
            "show_equipment",
            "equip_item",
            "unequip_item"
        ])

    def test_tool_lookup(self) -> None:
        definition = TOOL_REGISTRY.get("shop_list")

        assert definition is not None

        self.assertEqual(definition.schema, SHOP_LIST_TOOL)
        self.assertIs(definition.handler, shop_list)

    def test_unknown_tool(self) -> None:
        self.assertIsNone(
            TOOL_REGISTRY.get("unknown_tool")
        )

    def test_duplicate_tool_registration(self) -> None:
        definition = ToolDefinition(
            schema=SHOP_LIST_TOOL,
            handler=shop_list
        )

        with self.assertRaises(ValueError):
            ToolRegistry([definition, definition])

    def test_registered_handlers_are_callable(self) -> None:
        for tool in TOOL_REGISTRY.get_tools():
            with self.subTest(tool=tool["name"]):
                definition = TOOL_REGISTRY.get(tool["name"])

                assert definition is not None

                self.assertTrue(callable(definition.handler))

    def test_character_instructions(self) -> None:
        names = [
            "show_character",
            "show_character_stats",
            "show_equipment",
            "equip_item",
            "unequip_item"
        ]

        for name in names:
            with self.subTest(tool=name):
                definition = TOOL_REGISTRY.get(name)

                assert definition is not None

                self.assertEqual(
                    definition.instructions,
                    character_instructions
                )

    def test_merchant_instructions(self) -> None:
        for name in ("shop_list", "buy_item", "sell_item"):
            with self.subTest(tool=name):
                definition = TOOL_REGISTRY.get(name)

                assert definition is not None

                self.assertIsNone(definition.instructions)

    def test_empty_registry(self) -> None:
        registry = ToolRegistry([])

        self.assertEqual(registry.get_tools(), [])
        self.assertIsNone(registry.get("shop_list"))