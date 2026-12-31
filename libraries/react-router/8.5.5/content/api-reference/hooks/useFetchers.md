# useFetchers

_Applies to these modes: framework, data._

## Summary

Returns an array of all in-flight [`Fetcher`](https://api.reactrouter.com/v8/types/react-router.Fetcher.html)s. This is useful for components
throughout the app that didn't create the fetchers but want to use their submissions
to participate in optimistic UI.

```tsx
import { useFetchers } from "react-router";

function SomeComponent() {
  const fetchers = useFetchers();
  fetchers[0].formData; // FormData
  fetchers[0].state; // etc.
  // ...
}
```

## Signature

```tsx
function useFetchers(): (Fetcher & {
  key: string;
})[]
```

## Returns

An array of all in-flight [`Fetcher`](https://api.reactrouter.com/v8/types/react-router.Fetcher.html)s, each with a unique `key`
property.
