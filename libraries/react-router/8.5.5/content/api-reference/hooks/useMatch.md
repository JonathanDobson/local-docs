# useMatch

_Applies to these modes: framework, data, declarative._

## Summary

Returns a [`PathMatch`](https://api.reactrouter.com/v8/interfaces/react-router.PathMatch.html) object if the given pattern matches the current URL.
This is useful for components that need to know "active" state, e.g.
[`<NavLink>`](../components/NavLink).

## Signature

```tsx
function useMatch<Path extends string>(
  pattern: PathPattern<Path> | Path,
): PathMatch<ParamParseKey<Path>> | null
```

## Params

### pattern

The pattern to match against the current [`Location`](https://api.reactrouter.com/v8/interfaces/react-router.Location.html)

## Returns

The path match object if the pattern matches, `null` otherwise
