import React, { useState } from 'react'
import { searchModel } from './api'

export default function App() {
  const [model, setModel] = useState('')
  const [result, setResult] = useState(null)

  async function handleSearch(e) {
    e.preventDefault()
    const res = await searchModel(model)
    setResult(res)
  }

  return (
    <div style={{ padding: 20 }}>
      <h1>CarCompare</h1>
      <form onSubmit={handleSearch}>
        <input value={model} onChange={e => setModel(e.target.value)} placeholder="Modelo (ej: Corolla)" />
        <button type="submit">Buscar</button>
      </form>

      {result && (
        <div style={{ marginTop: 20 }}>
          <h2>Mejor opción</h2>
          <div>{result.best.title} — {result.best.price}€</div>

          <h3>Resultados</h3>
          <ul>
            {result.items.map(i => (
              <li key={i.id}><a href={i.url} target="_blank" rel="noreferrer">{i.title}</a> — {i.price}€</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}
