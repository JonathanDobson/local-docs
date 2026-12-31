# Optimistic UI

Optimistic UI updates with SWR mutation.

`pages/index.jsx`:

```jsx
import useSWR from 'swr'
import { useState } from 'react'
import { getTodos, addTodo } from '../api'
import '../styles.css'

export default function App() {
  const { data: todos = [], mutate, isLoading } = useSWR('todos', getTodos)
  const [text, setText] = useState('Learn SWR')
  const [shouldFail, setShouldFail] = useState(false)
  const [saving, setSaving] = useState(false)
  const [error, setError] = useState('')

  async function submit(event) {
    event.preventDefault()
    if (!text.trim() || saving) return
    const todo = { id: crypto.randomUUID(), text: text.trim() }
    setSaving(true)
    setError('')
    try {
      await mutate(addTodo(todo, shouldFail), {
        optimisticData: (current = []) => [...current, todo],
        rollbackOnError: true,
        populateCache: true,
        revalidate: false,
      })
      setText('')
    } catch (error) {
      setError(error.message)
    } finally {
      setSaving(false)
    }
  }

  return (
    <main>
      <h1>Optimistic UI</h1>
      <p>Items appear immediately. A failed save rolls the list back.</p>
      <form onSubmit={submit}>
        <input aria-label="New todo" value={text} onChange={(event) => setText(event.target.value)} />
        <button disabled={saving || isLoading || !text.trim()}>Add</button>
      </form>
      <label><input type="checkbox" checked={shouldFail}
        onChange={(event) => setShouldFail(event.target.checked)} /> Fail the save</label>
      {isLoading && <p>Loading…</p>}
      <ul>{todos.map((todo) => <li key={todo.id}>{todo.text}</li>)}</ul>
      {saving && <p>Saving…</p>}
      {error && <p role="alert">{error}</p>}
    </main>
  )
}
```

`api.js`:

```js
let todos = [{ id: '1', text: 'Try optimistic updates' }]

export async function getTodos() {
  return [...todos]
}

export async function addTodo(todo, shouldFail) {
  await new Promise((resolve) => setTimeout(resolve, 1500))
  if (shouldFail) throw new Error('Save failed. The optimistic item was rolled back.')
  todos = [...todos, todo]
  return [...todos]
}
```
