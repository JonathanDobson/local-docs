---
title: "HTMLInputElement: selectionchange event"
short-title: selectionchange
slug: Web/API/HTMLInputElement/selectionchange_event
page-type: web-api-event
browser-compat: api.HTMLInputElement.selectionchange_event
---

The **`selectionchange`** event of the [Selection API](/en-US/docs/Web/API/Selection) is fired when the text selection within an `<input>` element is changed in either extent or direction, whether the selection is a caret or a range of characters.

This event is not cancelable.

> [!NOTE]
> When you change the selection programmatically, for example by calling `setSelectionRange()`, the selection updates immediately, but the `selectionchange` event is queued as a task. Its listeners run later, after the current script finishes executing. This contrasts with events such as `focus` and `click`, whose listeners run synchronously when triggered by `focus()` and `click()`, respectively.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("selectionchange", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
onselectionchange = (event) => { }
```

## Event type

A generic `Event`.

## Examples

The example below shows how to get the text selected in an `<input>` element.

### HTML

```html
<div>
  Enter and select text here:<br /><input id="my-text" rows="2" cols="20" />
</div>
<div>selectionStart: <span id="start"></span></div>
<div>selectionEnd: <span id="end"></span></div>
<div>selectionDirection: <span id="direction"></span></div>
```

### JavaScript

```js
const myInput = document.getElementById("my-text");

myInput.addEventListener("selectionchange", () => {
  document.getElementById("start").textContent = myInput.selectionStart;
  document.getElementById("end").textContent = myInput.selectionEnd;
  document.getElementById("direction").textContent = myInput.selectionDirection;
});
```

### Result

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.selectionchange_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/selectionchange_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.selectionchange_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/selectionchange_event#browser_compatibility>_
