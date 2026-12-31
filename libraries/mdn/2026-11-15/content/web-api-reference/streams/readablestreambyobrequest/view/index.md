---
title: "ReadableStreamBYOBRequest: view property"
short-title: view
slug: Web/API/ReadableStreamBYOBRequest/view
page-type: web-api-instance-property
browser-compat: api.ReadableStreamBYOBRequest.view
---

> **Note:** This feature is available in Web Workers.

The **`view`** getter property of the `ReadableStreamBYOBRequest` interface returns the current view.

## Value

A [`Uint8Array`](/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array) [typed array](/en-US/docs/Web/JavaScript/Guide/Typed_arrays) representing the destination region to which the controller can write generated data.

`null` if the request has already been responded to, by calling `ReadableStreamBYOBRequest.respond()` or `ReadableStreamBYOBRequest.respondWithNewView()`.

## Examples

See the examples in `ReadableStreamBYOBRequest`.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ReadableStreamBYOBRequest.view`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/view#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ReadableStreamBYOBRequest.view`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/view#browser_compatibility>_

## See also

- [Using readable byte stream](/en-US/docs/Web/API/Streams_API/Using_readable_byte_streams)
