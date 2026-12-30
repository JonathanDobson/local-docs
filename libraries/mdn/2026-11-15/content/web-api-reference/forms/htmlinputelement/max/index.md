---
title: "HTMLInputElement: max property"
short-title: max
slug: Web/API/HTMLInputElement/max
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.max
---

The **`max`** property of the `HTMLInputElement` interface reflects the `<input>` element's [`max`](/en-US/docs/Web/HTML/Reference/Elements/input#max) attribute, which generally defines the maximum valid value for a numeric or date-time input. If the attribute is not explicitly set, the `max` property is an empty string.

## Value

A string representing the element's `max` value or an empty string if no `max` is explicitly set.

## Example

```js
const inputElement = document.querySelector("#time");
console.log(inputElement.max); // the current value of the max attribute
inputElement.max = "18:00:00"; // sets the max value to 6pm
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.max`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/max#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.max`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/max#browser_compatibility>_

## See also

- `<input>` of type `range`, `number`, `date`, `month`, `week`, and `time`
- `HTMLInputElement.min`
- `HTMLInputElement.value`
- `HTMLInputElement.type`
