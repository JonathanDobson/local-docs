---
title: "HTMLInputElement: type property"
short-title: type
slug: Web/API/HTMLInputElement/type
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.type
---

The **`type`** property of the `HTMLInputElement` interface indicates the kind of data allowed in the `<input>` element, for example a number, a date, or an email. Browsers will select the appropriate widget and behavior to help users to enter a valid value.

It reflects the [`type`](/en-US/docs/Web/HTML/Reference/Elements/input#type) attribute of the `<input>` element.

## Value

A string representing the type.

Its possible values are listed in the attribute's [input types](/en-US/docs/Web/HTML/Reference/Elements/input#input_types) section.

## Example

### HTML

```html
<input id="input1" type="date" />
```

### JavaScript

```js
const inputElement = document.querySelector("#input1");
console.log(inputElement.type); // Output: "date"
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.type`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/type#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.type`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/type#browser_compatibility>_

## See also

- `HTMLTextAreaElement.type` property
- `HTMLButtonElement.type` property
