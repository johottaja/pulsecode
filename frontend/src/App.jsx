import { useState, useRef } from 'react'
import './App.css'

function App() {
  const [input, setInput] = useState('')
  const [output, setOutput] = useState('')
  const [htmlTokens, setHtmlTokens] = useState(null)
  const [pulseTokens, setPulseTokens] = useState(null)
  const [isError, setIsError] = useState(false)
  const debounceRef = useRef(null)

  function handleChange(e) {
    const html = e.target.value
    setInput(html)
    clearTimeout(debounceRef.current)
    debounceRef.current = setTimeout(() => encodeHtml(html), 180)
  }

  async function encodeHtml(html) {
    if (!html.trim()) {
      setOutput('')
      setHtmlTokens(null)
      setPulseTokens(null)
      setIsError(false)
      return
    }
    try {
      const res = await fetch('/encode', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ html }),
      })
      const data = await res.json()
      setOutput(data.pulse)
      setHtmlTokens(data.html_tokens)
      setPulseTokens(data.pulse_tokens)
      setIsError(false)
    } catch (err) {
      setOutput(err.message)
      setHtmlTokens(null)
      setPulseTokens(null)
      setIsError(true)
    }
  }

  const savings = htmlTokens && pulseTokens
    ? Math.round((1 - pulseTokens / htmlTokens) * 100)
    : null

  return (
    <div className="encoder">
      <header className="encoder-header">
        <h1>PulseCode <span className="badge">Encoder</span></h1>
        {savings !== null && (
          <span className="savings">{savings}% fewer tokens</span>
        )}
      </header>
      <div className="panes">
        <div className="pane">
          <div className="pane-label">
            HTML Input
            {htmlTokens !== null && (
              <span className="token-count">{htmlTokens} tokens</span>
            )}
          </div>
          <textarea
            className="pane-input"
            value={input}
            onChange={handleChange}
            placeholder={'<button className="flex p-4 bg-blue-600 text-white">Submit</button>'}
            spellCheck={false}
          />
        </div>
        <div className="pane">
          <div className="pane-label">
            Pulse Output
            {pulseTokens !== null && (
              <span className="token-count">{pulseTokens} tokens</span>
            )}
          </div>
          <p className={`pane-output${isError ? ' error' : ''}${!output ? ' empty' : ''}`}>
            {output || 'Encoded pulse will appear here…'}
          </p>
        </div>
      </div>
    </div>
  )
}

export default App
