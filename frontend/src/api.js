const API = process.env.REACT_APP_API_URL || 'http://localhost:8000'

export async function searchModel(model) {
  const res = await fetch(`${API}/search?model=${encodeURIComponent(model)}`)
  if (!res.ok) throw new Error('Error buscando anuncios')
  return res.json()
}
