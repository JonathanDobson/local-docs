---
title: "HTMLMediaElement: setMediaKeys() method"
short-title: setMediaKeys()
slug: Web/API/HTMLMediaElement/setMediaKeys
page-type: web-api-instance-method
browser-compat: api.HTMLMediaElement.setMediaKeys
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

The **`setMediaKeys()`** method of the `HTMLMediaElement` interface sets the `MediaKeys` that will be used to decrypt media during playback.

It returns a `Promise` that fulfills if the new keys are successfully set, or rejects if keys cannot be set.

## Syntax

```js-nolint
setMediaKeys(mediaKeys)
```

### Parameters

- `mediaKeys`
  - : A `MediaKeys` object that the `HTMLMediaElement` can use for decryption of media data during playback.

### Return value

A `Promise` that fulfills with `undefined`.

### Exceptions

The returned promise may reject an error:

- `InvalidStateError` `DOMException`
  - : Media keys are already in the process of being attached, or the previous keys cannot be removed at the current time (for example, because the particular implementation does not allow removal during playback).
- `QuotaExceededError`
  - : The passed keys are already in use by another element, or the browser is unable to use it with this element for other reasons.
- `NotSupportedError` `DOMException`
  - : The media keys that are currently associated with the media cannot be disassociated, because this is not supported by either the CDM or the browser.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.setMediaKeys`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/setMediaKeys#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.setMediaKeys`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/setMediaKeys#browser_compatibility>_
