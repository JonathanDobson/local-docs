---
title: "HTMLInputElement: pattern property"
short-title: pattern
slug: Web/API/HTMLInputElement/pattern
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.pattern
---

The **`pattern`** property of the `HTMLInputElement` interface represents a [regular expression](/en-US/docs/Web/JavaScript/Guide/Regular_expressions) a non-null `<input>` value should match. It reflects the `<input>` element's [`pattern`](/en-US/docs/Web/HTML/Reference/Attributes/pattern) attribute.

The `pattern` property is valid for `text`, `search`, `url`, `tel`, `email`, and `password` types. It defines a regular expression that the input's `value` must match in order for the value to pass [constraint validation](/en-US/docs/Web/HTML/Guides/Constraint_validation).

If a non-`null` value doesn't conform to the constraints set by the `pattern` value, the `ValidityState` object's read-only `patternMismatch` property will be true.

## Value

A string.

## Examples

```js
const inputElement = document.getElementById("year");
console.log(inputElement.pattern);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.pattern`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/pattern#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.pattern`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/pattern#browser_compatibility>_

## See also

- `<input>`
- `HTMLInputElement.value`
- [Client-side validation](/en-US/docs/Web/HTML/Reference/Elements/input#client-side_validation)
- `:valid` and `:invalid` pseudo-classes
