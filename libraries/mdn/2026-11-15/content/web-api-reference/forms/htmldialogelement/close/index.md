---
title: "HTMLDialogElement: close() method"
short-title: close()
slug: Web/API/HTMLDialogElement/close
page-type: web-api-instance-method
browser-compat: api.HTMLDialogElement.close
---

The **`close()`** method of the `HTMLDialogElement` interface closes the `<dialog>`.
An optional string may be passed as an argument, updating the `returnValue` of the dialog.

The `close` event is fired after the dialog has closed.
Unlike when calling `HTMLDialogElement.requestClose()`, the close operation cannot be canceled.

## Syntax

```js-nolint
close()
close(returnValue)
```

### Parameters

- `returnValue` _(optional)_
  - : A string that replaces the existing value of `HTMLDialogElement.returnValue`.

### Return value

None (`undefined`).

## Examples

### Closing a dialog

The following example shows a button that, when clicked, opens a `<dialog>` via the `showModal()` method.
From there you can click the either _Close_ button to close the dialog (via the `close()` method).

The _Close_ button closes the dialog without a `returnValue`, while the _Close w/ return value_ button closes the dialog with a `returnValue`.

#### HTML

```html
<dialog id="dialog">
  <button type="button" id="close">Close</button>
  <button type="button" id="close-w-value">Close w/ return value</button>
</dialog>

<button id="open">Open dialog</button>
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 170px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

```js hidden
const logElement = document.getElementById("log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```js
const dialog = document.getElementById("dialog");
const openButton = document.getElementById("open");
const closeButton = document.getElementById("close");
const closeWithValueButton = document.getElementById("close-w-value");

// Update button opens a modal dialog
openButton.addEventListener("click", () => {
  // Reset the return value
  dialog.returnValue = "";
  // Show the dialog
  dialog.showModal();
});

// Close button closes the dialog box
closeButton.addEventListener("click", () => {
  dialog.close();
});

// Close button closes the dialog box with a return value
closeWithValueButton.addEventListener("click", () => {
  dialog.close(`Closed at ${new Date().toLocaleTimeString()}`);
});

// Form close button closes the dialog box
dialog.addEventListener("close", () => {
  log(`Dialog closed. Return value: "${dialog.returnValue}"`);
});
```

> [!NOTE]
>
> You know you can also automatically close a `<dialog>` by submitting a `<form>` element with a [`method="dialog"`](/en-US/docs/Web/HTML/Reference/Elements/form#method) attribute.

### Result

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLDialogElement.close`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLDialogElement.close`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close#browser_compatibility>_

## See also

- HTML `<dialog>` element
- The `close` event
- `HTMLDialogElement.requestClose()`
