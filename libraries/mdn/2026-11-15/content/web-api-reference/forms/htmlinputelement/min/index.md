---
title: "HTMLInputElement: min property"
short-title: min
slug: Web/API/HTMLInputElement/min
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.min
---

The **`min`** property of the `HTMLInputElement` interface reflects the `<input>` element's [`min`](/en-US/docs/Web/HTML/Reference/Elements/input#min) attribute, which generally defines the minimum valid value for a numeric or date-time input. If the attribute is not explicitly set, the `min` property is an empty string.

## Value

A string representing the element's `min` value or an empty string if no `min` is explicitly set.

## Example

```js
const inputElement = document.querySelector("#range");
console.log(inputElement.min); // the current value of the min attribute
inputElement.min = 0; // sets the min value to "0"
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.min`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/min#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.min`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/min#browser_compatibility>_

## See also

- `<input>` of type `range`, `number`, `date`, `month`, `week`, and `time`
- `HTMLInputElement.max`
- `HTMLInputElement.value`
- `HTMLInputElement.type`
