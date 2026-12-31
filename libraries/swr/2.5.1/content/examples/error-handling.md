# Error Handling

Error handling with SWR.

`pages/index.jsx`:

```jsx
import useSWR from 'swr'
import { useState } from 'react'
import '../styles.css'

async function fetcher([key, shouldFail]) {
  await new Promise((resolve) => setTimeout(resolve, 800))
  if (shouldFail) throw new Error('The simulated request failed. Try again!')
  return { message: 'Data loaded successfully.' }
}

export default function App() {
  const [shouldFail, setShouldFail] = useState(true)
  const { data, error, isLoading, isValidating, mutate } = useSWR(
    ['message', shouldFail], fetcher, { shouldRetryOnError: false }
  )

  return (
    <main>
      <h1>Error handling</h1>
      <p>This fetcher simulates a slow request that can fail.</p>
      <label>
        <input type="checkbox" checked={shouldFail}
          onChange={(event) => setShouldFail(event.target.checked)} />
        Fail the request
      </label>
      {isLoading && <p>Loading…</p>}
      {error && <p role="alert">{error.message}</p>}
      {data && <p>{data.message}</p>}
      <button onClick={() => mutate()} disabled={isValidating}>Retry</button>
    </main>
  )
}
```
