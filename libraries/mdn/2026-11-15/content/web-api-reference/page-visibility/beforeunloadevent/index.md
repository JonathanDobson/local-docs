---
title: BeforeUnloadEvent
slug: Web/API/BeforeUnloadEvent
page-type: web-api-interface
browser-compat: api.BeforeUnloadEvent
---

The **`BeforeUnloadEvent`** interface represents the event object for the `beforeunload` event, which is fired when the current window, contained document, and associated resources are about to be unloaded.

See the `beforeunload` event reference for detailed guidance on using this event.

## Instance properties

_Inherits properties from its parent, `Event`._

- `returnValue` _(deprecated)_
  - : When set to a [truthy](/en-US/docs/Glossary/Truthy) value, triggers a browser-controlled confirmation dialog asking users to confirm if they want to leave the page when they try to close or reload it. This is a legacy feature, and best practice is to trigger the dialog by invoking `event.preventDefault()`, while also setting `returnValue` to support legacy cases.

## Instance methods

_Inherits methods from its parent, `Event`._

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.BeforeUnloadEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/BeforeUnloadEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.BeforeUnloadEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/BeforeUnloadEvent#browser_compatibility>_

## See also

- `beforeunload` event
