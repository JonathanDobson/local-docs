---
title: "FormDataEvent: FormDataEvent() constructor"
short-title: FormDataEvent()
slug: Web/API/FormDataEvent/FormDataEvent
page-type: web-api-constructor
browser-compat: api.FormDataEvent.FormDataEvent
---

The **`FormDataEvent()`** constructor creates a new `FormDataEvent` object.

## Syntax

```js-nolint
new FormDataEvent(type, formEventInit)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers always set it to `formdata`.
- `options`
  - : An object that, _in addition of the properties defined in `Event()`_, can have the following properties:
    - `formData`
      - : A `FormData` object to pre-populate the `FormDataEvent` with.
        This would then be accessed through the `FormDataEvent.formData` property.

### Return value

A new `FormDataEvent` object.

## Examples

```js
const fd = new FormData();
fd.append("test", "test");

const fdEv = new FormDataEvent("formdata", { formData: fd });

for (const value of fdEv.formData.values()) {
  console.log(value);
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.FormDataEvent.FormDataEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FormDataEvent/FormDataEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.FormDataEvent.FormDataEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FormDataEvent/FormDataEvent#browser_compatibility>_

## See also

- `FormDataEvent`
