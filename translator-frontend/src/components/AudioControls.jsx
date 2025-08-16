export default function AudioControls({ recording, start, stop }) {
  return (
    <div className="flex justify-center gap-4 mt-4">
      {!recording ? (
        <button onClick={start} className="bg-green-500 px-4 py-2 rounded text-white">Start</button>
      ) : (
        <button onClick={stop} className="bg-red-500 px-4 py-2 rounded text-white">Stop</button>
      )}
    </div>
  )
}
