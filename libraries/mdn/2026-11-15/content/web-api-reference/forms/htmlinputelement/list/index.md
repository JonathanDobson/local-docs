---
title: "HTMLInputElement: list property"
short-title: list
slug: Web/API/HTMLInputElement/list
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.list
---

The **`list`** read-only property of the `HTMLInputElement` interface returns the `HTMLDataListElement` pointed to by the [`list`](/en-US/docs/Web/HTML/Reference/Elements/input#list) attribute of the element, or `null` if the `list` attribute is not defined or the `list` attribute's value is not associated with any `<datalist>` in the same tree.

> [!NOTE]
> This is a read-only property. To associate a `<datalist>` with an element, set the value of the `list` attribute with `setAttribute()`.

## Value

An `HTMLDataListElement` or `null`.

## Example

Given the following HTML:

```html
<label for="planet">Which planet are you from?</label>
<input id="planet" type="text" list="superhero" />
<datalist id="superhero">
  <option value="Azarath"></option>
  <option value="Krypton"></option>
  <option value="Tamaran"></option>
</datalist>
```

You can retrieve the `<datalist>` element associated with the `<input>`:

```js
const inputElement = document.querySelector("#planet");
console.log(inputElement.list); // returns the superhero HTMLDatalistElement
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.list`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/list#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.list`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/list#browser_compatibility>_

## See also

- `HTMLInputElement.value`
- `HTMLInputElement.type`
- `HTMLDataListElement`
- `HTMLOptionElement`
- `HTMLCollection`
- `<input>`
- `<datalist>`
- `<option>`
