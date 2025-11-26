# FastAPI + Twilio Media Stream Demo

A productionready starter for building AI voice agents with FastAPI and Twilio.

## Features

- `/voice` endpoint returns TwiML for call handling
- `/media-stream` WebSocket for real-time audio streaming
- Ready to integrate with STT/TTS/LLM services

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run server: `uvicorn main:app --reload`
3. Expose with ngrok: `ngrok http 8000` (or any port u like to use)
4. Configure Twilio webhook to your ngrok URL + `/voice`

## Tech Stacks

- FastAPI
- Twilio Voice + Media Streams
- WebSocket for real-time audio

## Next Steps

- Integrate with Whisper AI for STT
- Add OpenAI/Anthropic for conversational AI
- Implement TTS for AI responses
