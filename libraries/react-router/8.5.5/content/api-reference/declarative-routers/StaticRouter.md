# StaticRouter

_Applies to these modes: declarative._

## Summary

A [`<Router>`](../declarative-routers/Router) that may not navigate to any other [`Location`](https://api.reactrouter.com/v8/interfaces/react-router.Location.html).
This is useful on the server where there is no stateful UI.

## Signature

```tsx
function StaticRouter({
  basename,
  children,
  location: locationProp = "/",
}: StaticRouterProps)
```

## Props

### basename

The base URL for the static router (default: `/`)

### children

The child elements to render inside the static router

### location

The [`Location`](https://api.reactrouter.com/v8/interfaces/react-router.Location.html) to render the static router at (default: `/`)
