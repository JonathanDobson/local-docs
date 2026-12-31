---
title: "HTMLInputElement: labels property"
short-title: labels
slug: Web/API/HTMLInputElement/labels
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.labels
---

The **`HTMLInputElement.labels`** read-only property returns a `NodeList` of the `<label>` elements associated with the `<input>` element.
If the element has the type `hidden`, the property returns `null`.

## Value

A `NodeList`, or `null` if the element's type is `hidden`.

## Examples

### HTML

```html
<label id="label1" for="test">Label 1</label>
<input id="test" />
<label id="label2" for="test">Label 2</label>
```

### JavaScript

```js
const input = document.getElementById("test");
for (const label of input.labels) {
  console.log(label.textContent); // "Label 1" and "Label 2"
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.labels`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/labels#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.labels`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/labels#browser_compatibility>_
