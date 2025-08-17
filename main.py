# main.py
import asyncio
from inventory_agent import InventoryAgent

async def main():
    agent = InventoryAgent()

    # Example usage
    print(agent.add_item("Laptop", 10, 1200))
    print(agent.add_item("Mouse", 25, 20))

    print(agent.update_item(1, qty=15))  # update Laptop qty
    print(agent.delete_item(2))          # delete Mouse

    print("📦 Inventory List:")
    for row in agent.list_items():
        print(row)

if __name__ == "__main__":
    asyncio.run(main())
