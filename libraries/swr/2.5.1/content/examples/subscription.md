# Subscription

Real-time data subscription with SWR.

`pages/index.jsx`:

```jsx
import useSWRSubscription from 'swr/subscription'
import { useState } from 'react'
import '../styles.css'

function subscribe(key, { next }) {
  // Simulate a push source. A real app could listen to a WebSocket here.
  let count = 0
  const timer = setInterval(() => {
    next(null, { count: ++count, time: new Date().toLocaleTimeString() })
  }, 1000)
  return () => clearInterval(timer)
}

export default function App() {
  const [connected, setConnected] = useState(true)
  const { data, error } = useSWRSubscription(connected ? 'clock' : null, subscribe)

  return (
    <main>
      <h1>Subscription</h1>
      <p>A simulated event stream pushes a new value every second.</p>
      {error && <p role="alert">{error.message}</p>}
      <p>{!connected ? 'Disconnected' : data ? 'Event ' + data.count + ' at ' + data.time : 'Waiting for an event…'}</p>
      <button onClick={() => setConnected(!connected)}>
        {connected ? 'Disconnect' : 'Connect'}
      </button>
      <p>Disconnecting cleans up the subscription.</p>
    </main>
  )
}
```
