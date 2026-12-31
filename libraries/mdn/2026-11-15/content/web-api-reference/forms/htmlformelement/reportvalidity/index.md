---
title: "HTMLFormElement: reportValidity() method"
short-title: reportValidity()
slug: Web/API/HTMLFormElement/reportValidity
page-type: web-api-instance-method
browser-compat: api.HTMLFormElement.reportValidity
---

The **`reportValidity()`** method of the `HTMLFormElement` interface performs the same validity checking steps as the `checkValidity()` method. In addition, for each `invalid` event that was fired and not canceled, the browser displays the problem to the user.

## Syntax

```js-nolint
reportValidity()
```

### Parameters

None.

### Return value

Returns `true` if the associated controls' values have no validity problems; otherwise, returns `false`.

## Example

```js
document.forms["my-form"].addEventListener("submit", () => {
  document.forms["my-form"].reportValidity();
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLFormElement.reportValidity`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/reportValidity#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLFormElement.reportValidity`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/reportValidity#browser_compatibility>_

## See also

- `HTMLFormElement.checkValidity()`
- `<form>`
- [Learn: Client-side form validation](/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation)
- [Guide: Constraint validation](/en-US/docs/Web/HTML/Guides/Constraint_validation)
