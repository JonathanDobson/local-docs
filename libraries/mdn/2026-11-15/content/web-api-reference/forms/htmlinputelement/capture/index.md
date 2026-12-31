---
title: "HTMLInputElement: capture property"
short-title: capture
slug: Web/API/HTMLInputElement/capture
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.capture
---

The **`capture`** property of the `HTMLInputElement` interface reflects the `<input>` element's [`capture`](/en-US/docs/Web/HTML/Reference/Attributes/capture) attribute. Only relevant to the [`<input>` of type `file`](/en-US/docs/Web/HTML/Reference/Elements/input/file), the property and attribute specify whether, a new file should be captured from a user-facing (`user`) or outward facing (`environment`) camera or microphone. The type of file is defined the [`accept`](/en-US/docs/Web/HTML/Reference/Attributes/accept) attribute. If the attribute is not explicitly set, the `capture` property is an empty string.

## Value

A string; generally either `user` or `environment`, or an empty string (`""`).

## Example

```js
const inputElement = document.querySelector("avatar");
console.log(inputElement.capture); // the current value of the capture attribute
inputElement.capture = "user"; // sets the capture value
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.capture`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/capture#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.capture`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/capture#browser_compatibility>_

## See also

- `HTMLInputElement.type`
- `HTMLInputElement.multiple`
- `HTMLInputElement.accept`
- `HTMLInputElement.files`
- [File type specifiers](/en-US/docs/Web/HTML/Reference/Elements/input/file#unique_file_type_specifiers)
- [Using files from web applications](/en-US/docs/Web/API/File_API/Using_files_from_web_applications)
- [File API](/en-US/docs/Web/API/File_API)
