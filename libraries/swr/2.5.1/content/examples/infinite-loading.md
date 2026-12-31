# Infinite Loading

Infinite scrolling with useSWRInfinite.

`pages/index.jsx`:

```jsx
import useSWRInfinite from 'swr/infinite'
import { fetchPage } from '../api'
import '../styles.css'

const getKey = (pageIndex, previousPage) => {
  if (previousPage && !previousPage.length) return null
  return ['items', pageIndex]
}

export default function App() {
  const { data, error, size, setSize, isValidating } = useSWRInfinite(getKey, fetchPage)
  const items = data ? data.flat() : []
  const isLoadingMore = !data || data[size - 1] === undefined
  const isEmpty = data?.[data.length - 1]?.length === 0

  return (
    <main>
      <h1>Infinite loading</h1>
      <p>Load a simulated collection five items at a time.</p>
      {error && <p role="alert">{error.message}</p>}
      <ul>{items.map((item) => <li key={item.id}>{item.title}</li>)}</ul>
      <button disabled={isLoadingMore || isValidating || isEmpty}
        onClick={() => setSize(size + 1)}>
        {isEmpty ? 'No more items' : isLoadingMore ? 'Loading…' : 'Load more'}
      </button>
    </main>
  )
}
```

`api.js`:

```js
const items = Array.from({ length: 15 }, (_, i) => ({
  id: i + 1,
  title: 'Item ' + (i + 1),
}))

export async function fetchPage([key, pageIndex]) {
  await new Promise((resolve) => setTimeout(resolve, 600))
  return items.slice(pageIndex * 5, (pageIndex + 1) * 5)
}
```
