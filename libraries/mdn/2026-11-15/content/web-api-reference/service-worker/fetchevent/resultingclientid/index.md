---
title: "FetchEvent: resultingClientId property"
short-title: resultingClientId
slug: Web/API/FetchEvent/resultingClientId
page-type: web-api-instance-property
browser-compat: api.FetchEvent.resultingClientId
---

> **Note:** This feature is only available in Service Workers.

The **`resultingClientId`** read-only property of the
`FetchEvent` interface is the `id` of the
`client` that replaces the previous client during a page
navigation.

For example, when navigating from page A to page B `resultingClientId` is
the ID of the client associated with page B.

If the fetch request is a subresource request or the request's
[`destination`](/en-US/docs/Web/API/Request/destination) is
`report`, `resultingClientId` will be an empty string.

## Value

A string.

## Examples

```js
self.addEventListener("fetch", (event) => {
  console.log(event.resultingClientId);
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.FetchEvent.resultingClientId`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/resultingClientId#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.FetchEvent.resultingClientId`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/resultingClientId#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Using web workers](/en-US/docs/Web/API/Web_Workers_API/Using_web_workers)
