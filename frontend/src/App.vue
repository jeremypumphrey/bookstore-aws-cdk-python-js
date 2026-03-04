<template>
  <div style="padding:20px; font-family: system-ui, sans-serif;">
    <h1>Bookstore (Vue)</h1>

    <section style="margin-bottom:20px;">
      <h2>Add book</h2>
      <form @submit.prevent="addBook">
        <div><input v-model="title" placeholder="Title" required /></div>
        <div><input v-model="author" placeholder="Author" /></div>
        <div><textarea v-model="description" placeholder="Description"></textarea></div>
        <button type="submit">Add</button>
      </form>
    </section>

    <section style="margin-bottom:20px;">
      <h2>Search</h2>
      <input v-model="q" placeholder="Search..." />
      <button @click="fetchBooks(q)">Search</button>
      <button @click="clearSearch">Clear</button>
    </section>

    <section>
      <h2>Results ({{ books.length }})</h2>
      <ul>
        <li v-for="b in books" :key="b.bookId || b.id" style="margin-bottom:10px;">
          <strong>{{ b.title }}</strong> <span v-if="b.author">— {{ b.author }}</span>
          <div>{{ b.description }}</div>
          <button @click="removeBook(b.bookId || b.id)">Delete</button>
        </li>
      </ul>
    </section>
  </div>
</template>

<script>
const API_BASE = import.meta.env.VITE_API_BASE || 'https://example.com'
import { ref, onMounted } from 'vue'

export default {
  setup() {
    const books = ref([])
    const title = ref('')
    const author = ref('')
    const description = ref('')
    const q = ref('')

    async function fetchBooks(query) {
      const url = new URL(API_BASE + '/books')
      if (query) url.searchParams.set('q', query)
      const res = await fetch(url.toString())
      const data = await res.json()
      books.value = data
    }

    onMounted(() => fetchBooks())

    async function addBook() {
      const payload = { title: title.value, author: author.value, description: description.value }
      const res = await fetch(API_BASE + '/books', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      })
      if (res.ok) {
        title.value = ''; author.value = ''; description.value = ''
        fetchBooks(q.value)
      }
    }

    async function removeBook(id) {
      const res = await fetch(API_BASE + '/books/' + id, { method: 'DELETE' })
      if (res.ok) fetchBooks(q.value)
    }

    function clearSearch() {
      q.value = ''
      fetchBooks()
    }

    return { books, title, author, description, q, fetchBooks, addBook, removeBook, clearSearch }
  }
}
</script>
