from fastapi import FastAPI, Request, WebSocket
from fastapi.responses import Response
from twilio.twiml.voice_response import VoiceResponse, Connect

app = FastAPI()

@app.post("/voice")
async def voice_handler(request: Request):
    response = VoiceResponse()
    response.say("Hello from Fastapi and Twilio Media Stream demo 2342342")
    
    connect = Connect()
    connect.stream(url="wss://9da66f6b73e6.ngrok-free.app/media-stream")
    response.append(connect)
    
    xml = str(response)
    return Response(content=xml, media_type="application/xml")



@app.websocket("/media-stream")
async def media_stream(websocket: WebSocket):
       await websocket.accept()
       try:
           while True:
               data = await websocket.receive_bytes()

               # here we can forward audio to STT/AI model !!!!
               print(f"Received {len(data)} bytes")
       except Exception as e:
           print(f"Error: {e}")


@app.get("/health")
async def health():
    return {"status": "healthy"}