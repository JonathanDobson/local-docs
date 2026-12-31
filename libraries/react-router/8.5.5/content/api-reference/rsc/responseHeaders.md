# unstable_responseHeaders

_Applies to these modes: data, framework._

> **Warning**
>
> This API is experimental and subject to breaking changes in
> minor/patch releases. Please use with caution and pay **very** close attention
> to release notes for relevant changes.

## Summary

Returns the outgoing response headers for the current request. Use it to
set headers, such as `Set-Cookie`, from server functions, loaders, actions,
resource routes, and middleware (before calling `next()`). It doesn't
contain the incoming request headers. Use `unstable_getRequest()` for those.

`set`, `append`, and `delete` calls are applied in order, on top of its
other headers, to the response React Router creates for the route, so
middleware sees them on the response from `next()`, and its changes stay
on that response when it returns it. A fresh `Response`, `data()`, or
redirect that middleware returns or throws, before or after `next()`, keeps
its own headers and status and doesn't get them, unless middleware copies
them from the response `next()` returns. Error responses React Router
renders get them, with the error's status: for a thrown `Error`, or for a
non-redirect `Response` or `data()` thrown on a UI route, which renders the
route's `ErrorBoundary`. `Set-Cookie` headers are always appended, so `set`
and `delete` on `Set-Cookie` only affect the cookies set through
`unstable_responseHeaders()`.

Headers React Router manages, such as `Content-Type`, `Content-Length`, and
`Location`, can't be set. Writes throw once the response has been created,
which includes while server components render.

```tsx
"use server";
import { unstable_responseHeaders } from "react-router";
import { themeCookie } from "./cookies.server";

export async function setTheme(formData: FormData) {
  let theme = String(formData.get("theme"));
  unstable_responseHeaders().append(
    "Set-Cookie",
    await themeCookie.serialize(theme),
  );
}
```

## Signature

```tsx
function responseHeaders(): Headers
```

## Returns

The outgoing response `Headers` for the current request.
