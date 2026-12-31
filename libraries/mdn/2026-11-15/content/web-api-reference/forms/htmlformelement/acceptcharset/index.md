---
title: "HTMLFormElement: acceptCharset property"
short-title: acceptCharset
slug: Web/API/HTMLFormElement/acceptCharset
page-type: web-api-instance-property
browser-compat: api.HTMLFormElement.acceptCharset
---

The **`HTMLFormElement.acceptCharset`** property represents the character encoding for the given `<form>` element.

The specification allows a single case-insensitive value of `"UTF-8"`, reflecting the ubiquity of this encoding (historically multiple character encodings could be specified as a comma-separated or space-separated list).

This reflects the value of the form's [`accept-charset`](/en-US/docs/Web/HTML/Reference/Elements/form#accept-charset) HTML attribute.

## Value

A string which may be a case-insensitive match for `UTF-8`.

## Examples

```js
let charSet = document.forms["my-form"].acceptCharset;
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLFormElement.acceptCharset`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/acceptCharset#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLFormElement.acceptCharset`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/acceptCharset#browser_compatibility>_
