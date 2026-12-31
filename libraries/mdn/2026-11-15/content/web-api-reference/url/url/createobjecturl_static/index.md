---
title: "URL: createObjectURL() static method"
short-title: createObjectURL()
slug: Web/API/URL/createObjectURL_static
page-type: web-api-static-method
browser-compat: api.URL.createObjectURL_static
---

> **Note:** This feature is available in Web Workers, except for Service Workers.

The **`createObjectURL()`** static method of the `URL` interface
creates a string containing a [blob URL](/en-US/docs/Web/URI/Reference/Schemes/blob) pointing to the object given in the parameter.

For more information, see [blob URLs](/en-US/docs/Web/URI/Reference/Schemes/blob).

To release an object URL, call `revokeObjectURL()`.

> [!NOTE]
> This feature is _not_ available in [Service Workers](/en-US/docs/Web/API/Service_Worker_API) due to its
> potential to create memory leaks.

## Syntax

```js-nolint
URL.createObjectURL(object)
```

### Parameters

- `object`
  - : A `Blob` (such as a `File`) or `MediaSource` object to
    create an object URL for.

### Return value

A string containing an object URL that can be used to reference the
contents of the specified source `object`.

## Examples

See [Using object URLs to display images](/en-US/docs/Web/API/File_API/Using_files_from_web_applications#example_using_object_urls_to_display_images).

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.URL.createObjectURL_static`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URL/createObjectURL_static#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.URL.createObjectURL_static`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/URL/createObjectURL_static#browser_compatibility>_

## See also

- [Blob URLs](/en-US/docs/Web/URI/Reference/Schemes/blob)
- [Using files from web applications](/en-US/docs/Web/API/File_API/Using_files_from_web_applications)
- [Using object URLs to display images](/en-US/docs/Web/API/File_API/Using_files_from_web_applications#example_using_object_urls_to_display_images)
- `URL.revokeObjectURL()`
- `HTMLMediaElement.srcObject`
- `FileReader.readAsDataURL()`
