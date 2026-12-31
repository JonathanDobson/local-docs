# parsePath

_Applies to these modes: framework, data, declarative._

## Summary

Parses a string URL path into its separate pathname, search, and hash components.

## Signature

```tsx
function parsePath(path: string): Partial<Path>
```

## Params

### path

The URL path to parse.

## Returns

The parsed pathname, search, and hash components.
