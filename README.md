# livekit-voice-agent


This project demonstrates a minimal voice agent built using the LiveKit Agents Python SDK.

## Features

- AgentSession pipeline
    - STT (mocked with text input)
    - LLM (OpenAI)
    - TTS (mocked with text output)
- Custom Agent subclass
- Tool Calling using `@function_tool`
- Mock order status lookup
- Conversation transcript

## Architecture

```
User
    ↓
Mock STT (Text Input)
    ↓
OpenAI LLM
    ↓
Function Tool
    ↓
Mock TTS (Console Output)
```

## Installation

```bash
git clone https://github.com/yourusername/voice-agent-livekit.git

cd voice-agent-livekit

pip install -r requirements.txt
```

Create a `.env` file:

```
OPENAI_API_KEY=your_api_key
```

Run:

```bash
python main.py
```

---

## Tool

```python
get_order_status(order_id: str)
```

Returns a mocked order status.

---

## Future Improvements

- Real STT (Deepgram)
- Real TTS (ElevenLabs)
- Barge-in support
- Additional tools
- Error handling
