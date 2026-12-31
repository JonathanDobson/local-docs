---
title: "HTMLInputElement: files property"
short-title: files
slug: Web/API/HTMLInputElement/files
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.files
---

The **`HTMLInputElement.files`** property allows you to access the `FileList` selected with the [`<input type="file">`](/en-US/docs/Web/HTML/Reference/Elements/input/file) element.

## Value

A `FileList` object listing the selected files, if any, or `null` if the **`HTMLInputElement`** is not of `type="file"`.

## Examples

The example below shows how you can access the **`HTMLInputElement.files`** property and log the name, date modified, size, and type of each file selected by the user.

### HTML

```html
<input id="files" type="file" multiple />
```

### JavaScript

Note that **`HTMLInputElement.files`** still returns an instance of `FileList` even if no files are
selected.
Therefore it's safe to iterate through it with `for...of` without checking if any files are selected.

```js
const fileInput = document.getElementById("files");

console.log(fileInput.files instanceof FileList); // true even if empty

for (const file of fileInput.files) {
  console.log(file.name); // prints file name
  let fileDate = new Date(file.lastModified);
  console.log(fileDate.toLocaleDateString()); // prints legible date
  console.log(
    file.size < 1000 ? file.size : `${Math.round(file.size / 1000)}KB`,
  );
  console.log(file.type); // prints MIME type
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.files`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/files#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.files`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/files#browser_compatibility>_

## See also

- `DataTransfer.files`
