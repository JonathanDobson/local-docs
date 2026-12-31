---
title: "HTMLInputElement: minLength property"
short-title: minLength
slug: Web/API/HTMLInputElement/minLength
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.minLength
---

The **`minLength`** property of the `HTMLInputElement` interface indicates the minimum number of characters (in UTF-16 code units) required for the value of the `<input>` element to be valid. It reflects the element's [`minlength`](/en-US/docs/Web/HTML/Reference/Elements/input#minlength) attribute. `-1` means there is no minimum length requirement.

> [!NOTE]
> If the input has a value, and that value has fewer characters than the `minlength` attribute requires, the element is considered invalid and the `ValidityState` object's `tooShort` property will be `true`.

## Value

A number representing the element's `minlength` if present or `-1`.

## Example

Given the following HTML:

```html
<p>
  <label for="password">Your password</label>
  <input id="password" type="password" minlength="8" maxlength="20" />
</p>
```

You can use the `minLength` property to retrieve or set the `<input>`'s `minlength` attribute value:

```js
const inputElement = document.querySelector("#password");
console.log(`Element's minLength: ${inputElement.minLength}`); // "Element's minlength: 8"
inputElement.minLength = 12; // updates the element's minlength attribute value
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.minLength`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/minLength#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.minLength`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/minLength#browser_compatibility>_

## See also

- `HTMLInputElement.value`
- `HTMLInputElement.maxLength`
- `ValidityState.tooShort`
