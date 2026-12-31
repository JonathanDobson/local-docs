# useNavigationType

_Applies to these modes: framework, data, declarative._

## Summary

Returns the current [`Navigation`](https://api.reactrouter.com/v8/types/react-router.Navigation.html) action which describes how the router
came to the current [`Location`](https://api.reactrouter.com/v8/interfaces/react-router.Location.html), either by a pop, push, or replace on
the [`History`](https://developer.mozilla.org/en-US/docs/Web/API/History) stack.

## Signature

```tsx
function useNavigationType(): NavigationType
```

## Returns

The current [`NavigationType`](https://api.reactrouter.com/v8/enums/react-router.NavigationType.html) (`"POP"`, `"PUSH"`, or `"REPLACE"`)
