---
title: "SubmitEvent: submitter property"
short-title: submitter
slug: Web/API/SubmitEvent/submitter
page-type: web-api-instance-property
browser-compat: api.SubmitEvent.submitter
---

The read-only **`submitter`** property found on
the `SubmitEvent` interface specifies the submit button or other element
that was invoked to cause the form to be submitted.

## Value

An element, indicating the element that sent
the `submit` event to the form. While this
is often an `<input>` element whose [`type`](/en-US/docs/Web/HTML/Reference/Elements/input#type) is `submit` or a `<button>` element whose [`type`](/en-US/docs/Web/HTML/Reference/Elements/input#type) is `submit`, it could be some other element which has initiated a
submission process.

If the submission was not triggered by a button of some kind, the value of `submitter` is `null`.

## Examples

See [`SubmitEvent`](/en-US/docs/Web/API/SubmitEvent#examples) for example code.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.SubmitEvent.submitter`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent/submitter#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.SubmitEvent.submitter`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent/submitter#browser_compatibility>_
