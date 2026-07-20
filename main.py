import asyncio

from livekit.agents import AgentSession
from livekit.plugins.openai import LLM

from agent import FoodDeliveryAgent
from providers import WhisperSTT, ElevenLabsTTS




async def main():

    session = AgentSession(
        llm=LLM(model="gpt-4.1-mini")
    )

    agent = FoodDeliveryAgent()

    print("Food Delivery Assistant")
    print("-----------------------")

    while True:

        text = input("You: ")

        if text.lower() == "exit":
            break

        response = await session.run(
            agent=agent,
            input=text
        )

        print("Assistant:", response)

stt = WhisperSTT()
tts = ElevenLabsTTS()
if __name__ == "__main__":
    asyncio.run(main())
