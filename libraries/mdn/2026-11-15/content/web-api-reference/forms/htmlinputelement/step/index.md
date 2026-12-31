---
title: "HTMLInputElement: step property"
short-title: step
slug: Web/API/HTMLInputElement/step
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.step
---

The **`step`** property of the `HTMLInputElement` interface indicates the step by which numeric or date-time `<input>` elements can change. It reflects the element's [`step`](/en-US/docs/Web/HTML/Reference/Elements/input#step) attribute. Valid values include the string `"any"` or a string containing a positive floating point number. If the attribute is not explicitly set, the `step` property is an empty string.

## Value

A string representing the element's `step` value or an empty string if no step is explicitly set.

## Example

```js
const inputElement = document.querySelector('[type="number"]');
console.log(inputElement.step); // the current value of the step attribute
inputElement.step = 0.1; // sets the step value to "0.1"
inputElement.step = "any"; // sets the step to "any"
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.step`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/step#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.step`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/step#browser_compatibility>_

## See also

- `<input>` of type `range`, `number`, `date`, `month`, `week`, and `time`
- `HTMLInputElement.value`
- `HTMLInputElement.type`
