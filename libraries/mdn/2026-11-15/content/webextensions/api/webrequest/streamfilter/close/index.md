---
title: webRequest.StreamFilter.close()
slug: Mozilla/Add-ons/WebExtensions/API/webRequest/StreamFilter/close
page-type: webextension-api-function
browser-compat: webextensions.api.webRequest.StreamFilter.close
sidebar: addonsidebar
---

Closes the request. After this is called, no further response data will be passed to the browser's rendering engine and no more filter events will be given to the extension.

Note the difference between this function and `disconnect()`. With `disconnect()`, the browser will continue to process any further response data, but it won't be accessible through the filter. With `close()`, the browser will ignore any response data that hasn't already been passed through to the rendering engine.

You should always call `close()` or `disconnect()` once you don't need to interact with the response any further.

You can't call this function until after the `onstart` event has fired.

## Syntax

```js-nolint
filter.close()
```

### Parameters

None.

### Return value

None.

## Examples

This example will replace the page content with "replacement text":

```js
function listener(details) {
  let filter = browser.webRequest.filterResponseData(details.requestId);

  filter.onstart = (event) => {
    console.log("started");
    let encoder = new TextEncoder();
    filter.write(encoder.encode("replacement content"));
    filter.close();
  };
}

browser.webRequest.onBeforeRequest.addListener(
  listener,
  { urls: ["https://example.org/"], types: ["main_frame"] },
  ["blocking"],
);
```

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.webRequest.StreamFilter.close`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/webRequest/StreamFilter/close#browser_compatibility>_
