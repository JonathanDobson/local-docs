---
title: "HTMLFormElement: length property"
short-title: length
slug: Web/API/HTMLFormElement/length
page-type: web-api-instance-property
browser-compat: api.HTMLFormElement.length
---

The **`HTMLFormElement.length`**
read-only property returns the number of controls in the `<form>`
element.

You can access the list of the form's controls using the
`elements` property.

This includes both elements that are descendants of the `<form>`
element as well as elements that are made members of the form using their
`form` property.

Elements that are considered for this property are: `<button>`,
`<fieldset>`, `<input>` (with the exception
that any whose type is "image" are omitted for historical reasons),
`<object>`, `<output>`, `<select>`,
and `<textarea>`.

## Value

A number.

## Examples

```js
if (document.getElementById("form1").length > 1) {
  // more than one form control here
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLFormElement.length`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/length#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLFormElement.length`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/length#browser_compatibility>_
