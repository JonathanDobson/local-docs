---
title: "HTMLInputElement: cancel event"
short-title: cancel
slug: Web/API/HTMLInputElement/cancel_event
page-type: web-api-event
browser-compat: api.HTMLInputElement.cancel_event
---

The **`cancel`** event fires on an `<input>` element when the user cancels the file picker dialog via the <kbd>Esc</kbd> key or the cancel button and when the user re-selects the same files that were previously selected of `type="file"`.

This event is not cancelable but can bubble.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("cancel", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
oncancel = (event) => { }
```

## Event type

A generic `Event`.

## Examples

### Canceling an input element

#### HTML

```html
<label for="file">Select a file. Or don't.</label>
<input type="file" id="file" name="file" />

<div id="result"></div>
```

```css hidden
div {
  margin-bottom: 10px;
}
```

#### JavaScript

```js
const elem = document.getElementById("file");

const result = document.getElementById("result");

elem.addEventListener("cancel", () => {
  result.textContent = "Canceled.";
});

elem.addEventListener("change", () => {
  if (elem.files.length === 1) {
    result.textContent = "File Selected.";
  }
});
```

#### Result

Open the file selector, then close the selection dialog with the escape key or the cancel button. Both of these will cause the cancel event to be fired. Also, try selecting a local file on your machine; then reopen the file selection window and reselect the same file. This too causes the cancel event to be fired.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.cancel_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/cancel_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.cancel_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/cancel_event#browser_compatibility>_

## See also

- HTML `<input>` element
