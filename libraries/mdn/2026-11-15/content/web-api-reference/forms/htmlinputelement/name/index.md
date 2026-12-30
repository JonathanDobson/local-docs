---
title: "HTMLInputElement: name property"
short-title: name
slug: Web/API/HTMLInputElement/name
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.name
---

The **`name`** property of the `HTMLInputElement` interface indicates the name of the `<input>` element. It reflects the element's [`name`](/en-US/docs/Web/HTML/Reference/Elements/input#name) attribute.

## Value

A string representing the element's name.

## Example

Given the following HTML:

```html
<p>
  <label for="planet">Which planet were you born on?</label>
  <input id="planet" type="text" name="origin" />
</p>
```

You can use the `name` property to retrieve or set the `<input>`'s name:

```js
const inputElement = document.querySelector("#planet");
console.log(`Element's name: ${inputElement.name}`); // "Element's name: origin"
inputElement.name = "planet"; // updates the element's name
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.name`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/name#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.name`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/name#browser_compatibility>_

## See also

- `HTMLInputElement.value`
- `HTMLInputElement.type`
