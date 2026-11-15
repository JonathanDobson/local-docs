---
title: "Client: postMessage() method"
short-title: postMessage()
slug: Web/API/Client/postMessage
page-type: web-api-instance-method
browser-compat: api.Client.postMessage
---

> **Note:** This feature is only available in Service Workers.

The **`postMessage()`** method of the
`Client` interface allows a service worker to send a message to a client
(a `Window`, `Worker`, or `SharedWorker`). The
message is received in the `message` event on
`navigator.serviceWorker`.

## Syntax

```js-nolint
postMessage(message)
postMessage(message, transfer)
postMessage(message, options)
```

### Parameters

- `message`
  - : The message to send to the client. This can be any [structured-cloneable type](/en-US/docs/Web/API/Web_Workers_API/Structured_clone_algorithm).

    > [!NOTE]
    > A service worker is not in the same [agent cluster](/en-US/docs/Web/JavaScript/Reference/Execution_model#agent_clusters_and_memory_sharing) as its client, and therefore cannot share memory. `SharedArrayBuffer` objects, or buffer views backed by one, cannot be posted across agent clusters. Trying to do so will generate a `messageerror` event containing a `DataCloneError` `DOMException` on the receiving end.

- `transfer` _(optional)_
  - : An optional [array](/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array) of [transferable objects](/en-US/docs/Web/API/Web_Workers_API/Transferable_objects) to transfer ownership of. The ownership of these objects is given to the destination side and they are no longer usable on the sending side. These transferable objects are not automatically sent; they must either be contained in the message or be accessible to the recipient via other means, such as `MessagePort` via `MessageEvent.ports`.
- `options` _(optional)_
  - : An optional object containing the following properties:
    - `transfer` _(optional)_
      - : Has the same meaning as the `transfer` parameter.

### Return value

None (`undefined`).

## Examples

The code below sends a message from a service worker to a client. The client is fetched using the `get()` method on `clients`, which is a global in service worker scope.

```js
addEventListener("fetch", (event) => {
  event.waitUntil(
    (async () => {
      // Exit early if we don't have access to the client.
      // Eg, if it's cross-origin.
      if (!event.clientId) return;

      // Get the client.
      const client = await self.clients.get(event.clientId);
      // Exit early if we don't get the client.
      // Eg, if it closed.
      if (!client) return;

      // Send a message to the client.
      client.postMessage({
        msg: "Hey I just got a fetch from you!",
        url: event.request.url,
      });
    })(),
  );
});
```

Receiving that message:

```js
navigator.serviceWorker.addEventListener("message", (event) => {
  console.log(event.data.msg, event.data.url);
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Client.postMessage`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Client/postMessage#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Client.postMessage`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Client/postMessage#browser_compatibility>_
