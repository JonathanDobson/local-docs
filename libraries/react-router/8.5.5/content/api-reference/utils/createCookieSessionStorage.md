# createCookieSessionStorage

_Applies to these modes: framework, data._

## Summary

Creates and returns a SessionStorage object that stores all session data
directly in the session cookie itself.

This has the advantage that no database or other backend services are
needed, and can help to simplify some load-balanced scenarios. However, it
also has the limitation that serialized session data may not exceed the
browser's maximum cookie size. Trade-offs!

## Signature

```tsx
function createCookieSessionStorage<Data = SessionData, FlashData = Data>({
  cookie: cookieArg,
}: CookieSessionStorageOptions = {}): SessionStorage<Data, FlashData>
```

## Params

### options

Options for creating the cookie-backed session storage.

## Returns

A [`SessionStorage`](https://api.reactrouter.com/v8/interfaces/react-router.SessionStorage.html) object that stores all session data in its
cookie.
