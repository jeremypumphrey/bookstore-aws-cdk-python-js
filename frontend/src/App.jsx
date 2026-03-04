import React, { useEffect, useState } from 'react'

const API_BASE = import.meta.env.VITE_API_BASE || 'https://example.com' // replace at build time

export default function App() {
  const [books, setBooks] = useState([])
  const [title, setTitle] = useState('')
  const [author, setAuthor] = useState('')
  const [description, setDescription] = useState('')
  const [q, setQ] = useState('')

  async function fetchBooks(query) {
    const url = new URL(API_BASE + '/books')
    if (query) url.searchParams.set('q', query)
    const res = await fetch(url.toString())
    const data = await res.json()
    setBooks(data)
  }

  useEffect(() => { fetchBooks(); }, [])

  async function addBook(e) {
    e.preventDefault()
    const payload = { title, author, description }
    const res = await fetch(API_BASE + '/books', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    })
    if (res.ok) {
      setTitle(''); setAuthor(''); setDescription('')
      fetchBooks(q)
    }
  }

  async function removeBook(id) {
    const res = await fetch(API_BASE + '/books/' + id, { method: 'DELETE' })
    if (res.ok) fetchBooks(q)
  }

  return (
    <div style={{ padding: 20, fontFamily: 'system-ui, sans-serif' }}>
      <h1>Bookstore</h1>

      <section style={{ marginBottom: 20 }}>
        <h2>Add book</h2>
        <form onSubmit={addBook}>
          <div>
            <input placeholder="Title" value={title} onChange={e => setTitle(e.target.value)} required />
          </div>
          <div>
            <input placeholder="Author" value={author} onChange={e => setAuthor(e.target.value)} />
          </div>
          <div>
            <textarea placeholder="Description" value={description} onChange={e => setDescription(e.target.value)} />
          </div>
          <button type="submit">Add</button>
        </form>
      </section>

      <section style={{ marginBottom: 20 }}>
        <h2>Search</h2>
        <input placeholder="Search..." value={q} onChange={e => setQ(e.target.value)} />
        <button onClick={() => fetchBooks(q)}>Search</button>
        <button onClick={() => { setQ(''); fetchBooks(); }}>Clear</button>
      </section>

      <section>
        <h2>Results ({books.length})</h2>
        <ul>
          {books.map(b => (
            <li key={b.bookId || b.id} style={{ marginBottom: 10 }}>
              <strong>{b.title}</strong> {b.author ? `— ${b.author}` : ''}
              <div>{b.description}</div>
              <button onClick={() => removeBook(b.bookId || b.id)}>Delete</button>
            </li>
          ))}
        </ul>
      </section>
    </div>
  )
}
