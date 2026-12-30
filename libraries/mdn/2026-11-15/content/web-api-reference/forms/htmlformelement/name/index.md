---
title: "HTMLFormElement: name property"
short-title: name
slug: Web/API/HTMLFormElement/name
page-type: web-api-instance-property
browser-compat: api.HTMLFormElement.name
---

The **`HTMLFormElement.name`** property represents the name of
the current `<form>` element as a string.

If your `<Form>` element contains an element named _name_ then
that element overrides the `form.name` property, so that you can't access it.

## Value

A string.

## Examples

```js
const form1name = document.getElementById("form1").name;

if (form1name !== document.form.form1) {
  // Browser doesn't support this form of reference
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLFormElement.name`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/name#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLFormElement.name`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/name#browser_compatibility>_
