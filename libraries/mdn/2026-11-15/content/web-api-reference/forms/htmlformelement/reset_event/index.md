---
title: "HTMLFormElement: reset event"
short-title: reset
slug: Web/API/HTMLFormElement/reset_event
page-type: web-api-event
browser-compat: api.HTMLFormElement.reset_event
---

The **`reset`** event fires when a `<form>` is reset.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("reset", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
onreset = (event) => { }
```

## Event type

A generic `Event`.

## Examples

This example uses `EventTarget.addEventListener()` to listen for form resets, and logs the current `Event.timeStamp` whenever that occurs.

### HTML

```html
<form id="form">
  <label>Test checkbox: <input type="checkbox" /></label>
  <br /><br />
  <button type="reset">Reset form</button>
</form>
<p id="log"></p>
```

### JavaScript

```js
const form = document.getElementById("form");
const log = document.getElementById("log");

function logReset(event) {
  log.textContent = `Form reset! Timestamp: ${event.timeStamp}`;
}

form.addEventListener("reset", logReset);
```

### Result

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLFormElement.reset_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/reset_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLFormElement.reset_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/reset_event#browser_compatibility>_

## See also

- HTML `<form>` element
