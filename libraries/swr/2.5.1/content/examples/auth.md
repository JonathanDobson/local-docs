# Authentication

Authentication state management with SWR.

`pages/index.jsx`:

```jsx
import useSWR from 'swr'
import { useState } from 'react'
import { getUser, login, logout } from '../api'
import '../styles.css'

function Profile() {
  const { data: user, isLoading } = useSWR('user', getUser)
  if (isLoading) return <p>Loading profile…</p>
  return <p>{user ? 'Welcome, ' + user.name + '!' : 'You are logged out.'}</p>
}

export default function App() {
  const { data: user, mutate, isLoading } = useSWR('user', getUser)
  const [busy, setBusy] = useState(false)

  async function changeSession() {
    setBusy(true)
    try {
      if (user) await logout()
      else await login()
      await mutate()
    } finally {
      setBusy(false)
    }
  }

  return (
    <main>
      <h1>Authentication</h1>
      <p>A simulated session: logging in updates every component sharing the user key.</p>
      <Profile />
      <button disabled={busy || isLoading} onClick={changeSession}>
        {busy ? 'Updating…' : user ? 'Log out' : 'Log in as Ada'}
      </button>
      <Profile />
    </main>
  )
}
```

`api.js`:

```js
// In-memory demo only. A real application uses an authenticated server API.
let user = null
const delay = () => new Promise((resolve) => setTimeout(resolve, 500))

export async function getUser() {
  await delay()
  return user
}

export async function login() {
  await delay()
  user = { name: 'Ada' }
}

export async function logout() {
  await delay()
  user = null
}
```
