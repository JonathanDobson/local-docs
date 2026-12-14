---
title: "ServiceWorkerGlobalScope: contentdelete event"
short-title: contentdelete
slug: Web/API/ServiceWorkerGlobalScope/contentdelete_event
page-type: web-api-event
status:
  - experimental
browser-compat: api.ServiceWorkerGlobalScope.contentdelete_event
---

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is only available in Service Workers.

The **`contentdelete`** event of the `ServiceWorkerGlobalScope` interface is fired when an item is removed from the indexed content via the user agent.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("contentdelete", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
oncontentdelete = (event) => { }
```

## Event type

A `ContentIndexEvent`. Inherits from `Event`.

## Examples

The following example uses a `contentdelete` event handler to remove cached content related to the deleted index item.

```js
self.addEventListener("contentdelete", (event) => {
  const deletion = caches
    .open("cache-name")
    .then((cache) =>
      Promise.all([
        cache.delete(`/icon/${event.id}`),
        cache.delete(`/content/${event.id}`),
      ]),
    );
  event.waitUntil(deletion);
});
```

You can also set up the event handler using the `oncontentdelete` property (but note that this replaces other event listeners added using `oncontentdelete`, if any):

```js
self.oncontentdelete = (event) => {
  // …
};
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerGlobalScope.contentdelete_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/contentdelete_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerGlobalScope.contentdelete_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/contentdelete_event#browser_compatibility>_

## See also

- [Content index API](/en-US/docs/Web/API/Content_Index_API)
- [An introductory article on the Content Index API](https://developer.chrome.com/docs/capabilities/web-apis/content-indexing-api)
