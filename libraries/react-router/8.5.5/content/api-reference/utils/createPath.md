# createPath

_Applies to these modes: framework, data, declarative._

## Summary

Creates a string URL path from the given pathname, search, and hash components.

## Signature

```tsx
function createPath({
  pathname = "/",
  search = "",
  hash = "",
}: Partial<Path>)
```

## Params

### path

The pathname, search, and hash components to combine.

## Returns

The combined URL path.
