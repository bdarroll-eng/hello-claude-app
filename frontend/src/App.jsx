import { useState } from 'react'
import './App.css'

// COMPONENT: A reusable button
// Props: label, color, onClick — passed from parent
function ActionButton({ label, color, onClick }) {
  return (
    <button
      className="action-btn"
      style={{ background: color }}
      onClick={onClick}
    >
      {label}
    </button>
  )
}

// MAIN COMPONENT: The whole app
function App() {
  // STATE: These values change over time, React re-renders when they do
  const [name, setName] = useState('')
  const [message, setMessage] = useState('Hello, World!')

  // FUNCTIONS: Call our Flask API
  async function handleGreet() {
    const res = await fetch(`/api/greet?name=${encodeURIComponent(name || 'World')}`)
    const data = await res.json()
    setMessage(data.message)  // React updates the <h1> automatically
  }

  async function handleShout() {
    const res = await fetch(`/api/shout?name=${encodeURIComponent(name || 'World')}`)
    const data = await res.json()
    setMessage(data.message)
  }

  async function handleReverse() {
    const res = await fetch(`/api/reverse?name=${encodeURIComponent(name || 'World')}`)
    const data = await res.json()
    setMessage(data.message)
  }

  // JSX: HTML-like syntax that React renders
  return (
    <div className="container">
      <h1 className="greeting">{message}</h1>

      <div className="input-group">
        <input
          type="text"
          placeholder="Enter a name..."
          value={name}                              // Controlled by state
          onChange={(e) => setName(e.target.value)}  // Updates state on every keystroke
          onKeyDown={(e) => e.key === 'Enter' && handleGreet()}
          autoFocus
        />

        {/* PROPS: We pass label, color, onClick to each ActionButton */}
        <ActionButton label="Greet"    color="#48bb78" onClick={handleGreet} />
        <ActionButton label="Shout!"   color="#ed8936" onClick={handleShout} />
        <ActionButton label="Reverse!" color="#9f7aea" onClick={handleReverse} />
      </div>
    </div>
  )
}

export default App
