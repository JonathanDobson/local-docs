---
title: "URL: revokeObjectURL() static method"
short-title: revokeObjectURL()
slug: Web/API/URL/revokeObjectURL_static
page-type: web-api-static-method
browser-compat: api.URL.revokeObjectURL_static
---

> **Note:** This feature is available in Web Workers, except for Service Workers.

The **`revokeObjectURL()`** static method of the `URL` interface
releases an existing object URL which was previously created by calling
`URL.createObjectURL()`.

For more information, see [blob URLs](/en-US/docs/Web/URI/Reference/Schemes/blob).

Call this method when you've finished
using an object URL to let the browser know not to keep the reference to the file any
longer.

If the `objectURL` argument passed is not a currently-active object URL — for example if it is an invalid URL, non-object URL, or is already revoked — then calling this method does nothing.

> [!NOTE]
> This method is _not_ available in [Service Workers](/en-US/docs/Web/API/Service_Worker_API), due to
> issues with the `Blob` interface's life cycle and the potential for leaks.

## Syntax

```js-nolint
URL.revokeObjectURL(objectURL)
```

### Parameters

- `objectURL`
  - : A string representing an object URL that was previously created by
    calling `createObjectURL()`.

### Return value

None (`undefined`).

## Examples

See [Using object URLs to display images](/en-US/docs/Web/API/File_API/Using_files_from_web_applications#example_using_object_urls_to_display_images).

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.URL.revokeObjectURL_static`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URL/revokeObjectURL_static#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.URL.revokeObjectURL_static`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URL/revokeObjectURL_static#browser_compatibility>_

## See also

- [Blob URLs](/en-US/docs/Web/URI/Reference/Schemes/blob)
- [Using files from web applications](/en-US/docs/Web/API/File_API/Using_files_from_web_applications)
- [Using object URLs to display images](/en-US/docs/Web/API/File_API/Using_files_from_web_applications#example_using_object_urls_to_display_images)
- `URL.createObjectURL()`
