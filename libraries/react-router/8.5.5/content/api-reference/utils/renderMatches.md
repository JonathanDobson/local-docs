# renderMatches

_Applies to these modes: framework, data, declarative._

## Summary

Renders the result of [`matchRoutes`](../utils/matchRoutes) into a React element.

## Signature

```tsx
function renderMatches(
  matches: RouteMatch[] | null,
): React.ReactElement | null
```

## Params

### matches

The array of [route matches](https://api.reactrouter.com/v8/interfaces/react-router.RouteMatch.html) to render

## Returns

A React element that renders the matched routes or `null` if no matches
