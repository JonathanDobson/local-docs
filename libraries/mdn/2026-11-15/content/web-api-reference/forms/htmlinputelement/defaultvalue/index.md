---
title: "HTMLInputElement: defaultValue property"
short-title: defaultValue
slug: Web/API/HTMLInputElement/defaultValue
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.defaultValue
---

The **`defaultValue`** property of the `HTMLInputElement` interface indicates the original (or default) value of the `<input>` element. It reflects the element's [`value`](/en-US/docs/Web/HTML/Reference/Elements/input#value) attribute.

## Value

A string representing the default, or original, value of the `<input>` element.

## Example

Given the following HTML:

```html
<label for="planet">Which planet were you born on?</label>
<input id="planet" type="text" value="Azarath" />
```

The following will provide the same results, no matter what the user enters into the text input.

```js
const inputElement = document.querySelector("#planet");
console.log(`Original value: ${inputElement.defaultValue}`); // "Original value: Azarath"
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.defaultValue`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/defaultValue#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.defaultValue`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/defaultValue#browser_compatibility>_

## See also

- `HTMLInputElement.value`
- `HTMLInputElement.type`
