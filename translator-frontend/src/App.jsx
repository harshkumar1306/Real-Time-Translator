import { useState, useEffect, useRef } from 'react'
import { useRecorder } from './hooks/useRecorder'
import AudioControls from './components/AudioControls'
import TranslationOutput from './components/TranslationOutput'

export default function App() {
  const [socket, setSocket] = useState(null)
  const [data, setData] = useState({ transcript: '', translation: '', audio: '' })

  useEffect(() => {
    const ws = new WebSocket('ws://localhost:8000/ws')
    ws.onmessage = (event) => {
      const msg = JSON.parse(event.data)
      setData(msg)
    }
    setSocket(ws)

    return () => ws.close()
  }, [])

  const sendAudio = (chunk) => {
    if (socket?.readyState === 1) {
      socket.send(chunk)
    }
  }

  const sendEndSignal = () => {
    if (socket?.readyState === 1) {
      socket.send(JSON.stringify({ end_of_audio: true }))
    }
  }

  const { start, stop, recording } = useRecorder(sendAudio, sendEndSignal)

  return (
    <div className="max-w-xl mx-auto p-6 text-center">
      <h1 className="text-2xl font-bold mb-4">🌐 Real-Time Translator</h1>
      <AudioControls recording={recording} start={start} stop={stop} />
      <TranslationOutput {...data} />
    </div>
  )
}
