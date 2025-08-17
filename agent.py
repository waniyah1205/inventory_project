from agents import Agent
from tools import get_stock, list_low_stock, add_product, update_stock, delete_product

inventory_agent = Agent(
    name="Inventory Manager",
    instructions=(
        "You manage a store's inventory. You understand commands to add, update, delete, "
        "and check product stock."
    ),
    tools=[get_stock, list_low_stock, add_product, update_stock, delete_product],
)
