# unstable_responseStatus

_Applies to these modes: data, framework._

> **Warning**
>
> This API is experimental and subject to breaking changes in
> minor/patch releases. Please use with caution and pay **very** close attention
> to release notes for relevant changes.

## Summary

Sets the status of the response for the current request. Use it from server
functions, loaders, actions, resource routes, and middleware (before calling
`next()`), for example to return a 4xx status when a form submission fails
validation.

The status replaces the one React Router would use for the route's
response. It doesn't apply to redirects, to errors (when a loader, action, or
middleware throws, the error's status is used), or to a `Response` that
middleware returns or throws, which keeps its own status. Use `redirect()` to
redirect.

Throws once the response has been created, which includes while server
components render.

```tsx
"use server";
import { unstable_responseStatus } from "react-router";

export async function subscribe(formData: FormData) {
  if (!formData.get("email")) {
    unstable_responseStatus(400);
    return { error: "Email is required" };
  }
  // ...
}
```

## Signature

```tsx
function responseStatus(status: number): void
```

## Params

### status

The HTTP status code, from 200 to 599 excluding redirects and statuses without a body (204, 205).

## Returns

No return value.
