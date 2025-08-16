import { useState, useRef } from 'react'

export function useRecorder(onData, onStop) {
  const [recording, setRecording] = useState(false)
  const mediaRecorderRef = useRef(null)

  const start = async () => {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
    const recorder = new MediaRecorder(stream, { mimeType: 'audio/webm' })

    recorder.ondataavailable = (e) => {
      if (e.data.size > 0) {
        e.data.arrayBuffer().then((buf) => {
          onData(new Uint8Array(buf))
        })
      }
    }

    recorder.onstop = () => {
      onStop()
    }

    recorder.start(250) // send chunks every 250ms
    mediaRecorderRef.current = recorder
    setRecording(true)
  }

  const stop = () => {
    mediaRecorderRef.current?.stop()
    setRecording(false)
  }

  return { start, stop, recording }
}
