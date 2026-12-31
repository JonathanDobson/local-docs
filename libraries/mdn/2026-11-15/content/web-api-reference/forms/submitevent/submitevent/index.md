---
title: "SubmitEvent: SubmitEvent() constructor"
short-title: SubmitEvent()
slug: Web/API/SubmitEvent/SubmitEvent
page-type: web-api-constructor
browser-compat: api.SubmitEvent.SubmitEvent
---

The **`SubmitEvent()`** constructor creates and returns a new `SubmitEvent` object,
which is used to represent a `submit` event
fired at an HTML [form](/en-US/docs/Learn_web_development/Extensions/Forms).

## Syntax

```js-nolint
new SubmitEvent(type)
new SubmitEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers always set it to `submit`.
- `options` _(optional)_
  - : An object that, _in addition of the properties defined in `Event()`_, can have the following properties:
    - `submitter` _(optional)_
      - : An `HTMLElement` object that is the submit button that triggered the form submission.

### Return value

A `SubmitEvent` object configured using the given inputs.

## Examples

This code snippet locates a form in the current document, and then an HTML
`<button>` within the form with the class `submit` on it.
Next, a new `SubmitEvent` is created, configured with
its `submitter` set to the identified button
(or `null` if the button wasn't found). Then the event is sent to the form,
telling the form that it's been submitted by the button.

```js
const form = document.querySelector("form");
const formTrigger = form.querySelector("button.submit");
const submitEvent = new SubmitEvent("submit", { submitter: formTrigger });

form.dispatchEvent(submitEvent);
```

This is a somewhat contrived example, as you can do nearly all of this much more
easily, but this gives you deep control over the process that can be useful.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.SubmitEvent.SubmitEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent/SubmitEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.SubmitEvent.SubmitEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent/SubmitEvent#browser_compatibility>_
