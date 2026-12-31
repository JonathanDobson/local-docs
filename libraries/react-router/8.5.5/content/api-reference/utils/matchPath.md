# matchPath

_Applies to these modes: framework, data, declarative._

## Summary

Performs pattern matching on a URL pathname and returns information about
the match.

Throws if the pattern contains more than 12 optional (`?`) markers.

## Signature

```tsx
function matchPath<Path extends string>(
  pattern: PathPattern<Path> | Path,
  pathname: string,
): PathMatch<ParamParseKey<Path>> | null
```

## Params

### pattern

The pattern to match against the URL pathname. This can be a string or a [`PathPattern`](https://api.reactrouter.com/v8/interfaces/react-router.PathPattern.html) object. If a string is provided, it will be
treated as a pattern with `caseSensitive` set to `false` and `end` set to
`true`.

### pathname

The URL pathname to match against the pattern.

## Returns

A path match object if the pattern matches the pathname,
or `null` if it does not match.
