# resolvePath

_Applies to these modes: framework, data, declarative._

## Summary

Returns a resolved [`Path`](https://api.reactrouter.com/v8/interfaces/react-router.Path.html) object relative to the given pathname.

## Signature

```tsx
function resolvePath(to: To, fromPathname = "/"): Path
```

## Params

### to

The path to resolve, either a string or a partial [`Path`](https://api.reactrouter.com/v8/interfaces/react-router.Path.html) object.

### fromPathname

The pathname to resolve the path from. Defaults to `/`.

## Returns

A [`Path`](https://api.reactrouter.com/v8/interfaces/react-router.Path.html) object with the resolved pathname, search, and hash.
