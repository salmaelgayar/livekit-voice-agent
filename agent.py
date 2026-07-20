from livekit.agents import Agent

from tools import get_order_status


class FoodDeliveryAgent(Agent):

    def __init__(self):

        super().__init__(
            instructions="""
You are a customer support assistant for a food delivery app.

Whenever the user asks about an order,
use the get_order_status tool.
"""
        )

        self.get_order_status = get_order_status
