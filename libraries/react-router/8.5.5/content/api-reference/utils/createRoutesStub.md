# createRoutesStub

_Applies to these modes: framework, data._

## Summary

Creates a React component that renders the provided routes in a test-friendly
React Router context.

Use this to unit test components that rely on router context, such as
`loaderData`, `actionData`, and route matches.

## Signature

```tsx
function createRoutesStub(
  routes: StubRouteObject[],
  _context?: RouterContextProvider,
)
```

## Params

### routes

The route objects to render in the test router.

### _context

An optional [`RouterContextProvider`](../utils/RouterContextProvider) for supplying application context values to route middleware, loaders, and actions.

## Returns

A React component that renders the test router.
