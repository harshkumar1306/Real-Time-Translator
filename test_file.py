import asyncio
import websockets
import json

async def test_websocket():
    uri = "ws://localhost:8000/ws"

    async with websockets.connect(uri, max_size=2**25) as websocket:
        print("✅ Connected to WebSocket")

        # Send language config
        config_payload = {
            "source_language": "en",
            "target_language": "hi",
            "voice": "hi-IN-SwaraNeural"
        }
        await websocket.send(json.dumps(config_payload))
        print("⚙️ Sent language config")

        # Read real audio file (must be .webm)
        with open("sample.webm", "rb") as f:
            audio_data = f.read()

        await websocket.send(audio_data)
        print("🎙️ Sent real audio data")

        # Signal end of audio
        await websocket.send(json.dumps({"end_of_audio": True}))
        print("🛑 Sent end_of_audio signal")

        # Wait for backend response
        response = await websocket.recv()
        print("\n🎉 Received response from backend:")
        print(response)

if __name__ == "__main__":
    asyncio.run(test_websocket())
