from abc import ABC, abstractmethod

class SpeechToTextProvider(ABC):
    @abstractmethod
    async def transcribe(self, audio):
        pass

class DeepgramSTT(SpeechToTextProvider):
    async def transcribe(self, audio):
        return "Transcript from Deepgram"

class WhisperSTT(SpeechToTextProvider):
    async def transcribe(self, audio):
        return "Transcript from Whisper"


class TextToSpeechProvider(ABC):
    @abstractmethod
    async def speak(self, text):
        pass

class ElevenLabsTTS(TextToSpeechProvider):
    async def speak(self, text):
        print(f"ElevenLabs: {text}")

class OpenAITTS(TextToSpeechProvider):
    async def speak(self, text):
        print(f"OpenAI TTS: {text}")
