---
title: "HTMLFormElement: method property"
short-title: method
slug: Web/API/HTMLFormElement/method
page-type: web-api-instance-property
browser-compat: api.HTMLFormElement.method
---

The **`HTMLFormElement.method`** property represents the
HTTP method used to submit the `<form>`.

Unless explicitly specified, the default method is 'get'.

## Value

A string.

## Examples

```js
document.forms["my-form"].method = "post";

const formElement = document.createElement("form"); // Create a form
document.body.appendChild(formElement);
console.log(formElement.method); // 'get'
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLFormElement.method`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/method#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLFormElement.method`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/method#browser_compatibility>_
