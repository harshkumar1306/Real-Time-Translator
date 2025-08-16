export default function TranslationOutput({ transcript, translation, audio }) {
  const playAudio = () => {
    const audioBlob = new Blob([Uint8Array.from(atob(audio), c => c.charCodeAt(0))], { type: 'audio/mp3' })
    const audioURL = URL.createObjectURL(audioBlob)
    new Audio(audioURL).play()
  }

  return (
    <div className="mt-6">
      <p><strong>Transcript:</strong> {transcript}</p>
      <p><strong>Translation:</strong> {translation}</p>
      {audio && <button onClick={playAudio} className="mt-2 bg-blue-500 text-white px-3 py-1 rounded">🔊 Play Audio</button>}
    </div>
  )
}
