---
title: "HTMLFormElement: enctype property"
short-title: enctype
slug: Web/API/HTMLFormElement/enctype
page-type: web-api-instance-property
browser-compat: api.HTMLFormElement.enctype
---

The **`HTMLFormElement.enctype`** property is the MIME type of content that is used
to submit the form to the server. Possible values are:

- `application/x-www-form-urlencoded`: The initial default type.
- `multipart/form-data`: The type that allows file `<input>`
  element(s) to upload file data.
- `text/plain`: Ambiguous format, human-readable content not reliably interpretable by computer.

This value can be overridden by a [`formenctype`](/en-US/docs/Web/HTML/Reference/Elements/button#formenctype) attribute
on a `<button>` or `<input>` element.

## Value

A string.

## Examples

```js
form.enctype = "application/x-www-form-urlencoded";
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLFormElement.enctype`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/enctype#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLFormElement.enctype`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/enctype#browser_compatibility>_
