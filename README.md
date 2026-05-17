# Sahayak: Voice AI Fee Collection Agent

Sahayak ("The Assistant") is an autonomous, real-time voice agent built using the LiveKit Agents framework. Designed for automated operational workflows, it securely interacts with customers over voice channels to verify account details and dynamically trigger transactional payment reminders via SMS.

## Architecture & Stack

The agent utilizes a decoupled, multimodal architecture to maintain low-latency, natural voice conversations:

* **Orchestration:** LiveKit Agents SDK (Event-driven, real-time audio pipeline)
* **Voice Activity Detection (VAD):** Silero VAD (Optimized for silence/speech boundary detection)
* **Speech-to-Text (STT):** Deepgram (High-accuracy, low-latency transcription)
* **Brain (LLM):** Gemini 2.0 Flash (Function-calling / Tool-use model)
* **Text-to-Speech (TTS):** Cartesia (Expressive, ultra-low-latency voice synthesis)