from livekit.agents import function_tool


@function_tool
async def get_order_status(order_id: str) -> str:
    """
    Mock order lookup.
    """

    database = {
        "123": "Order 123 is being prepared.",
        "456": "Order 456 is out for delivery.",
        "789": "Order 789 has been delivered."
    }

    return database.get(
        order_id,
        "Order not found."
    )
