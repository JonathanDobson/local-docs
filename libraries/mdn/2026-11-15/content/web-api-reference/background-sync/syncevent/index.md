---
title: SyncEvent
slug: Web/API/SyncEvent
page-type: web-api-interface
browser-compat: api.SyncEvent
---

> **Note:** This feature is only available in Service Workers.

The **`SyncEvent`** interface of the Background Synchronization API represents a sync action that is dispatched on the `ServiceWorkerGlobalScope` of a ServiceWorker.

This interface inherits from the `ExtendableEvent` interface.

## Constructor

- `SyncEvent()`
  - : Creates a new `SyncEvent` object.

## Instance properties

_Inherits properties from its parent, `ExtendableEvent` and `Event`_.

- `SyncEvent.tag` _(read-only)_
  - : Returns the developer-defined identifier for this `SyncEvent`.
- `SyncEvent.lastChance` _(read-only)_
  - : Returns `true` if the user agent will not make further synchronization attempts after the current attempt.

## Instance methods

_Inherits methods from its parent, `ExtendableEvent` and `Event`_.

None.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.SyncEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/SyncEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.SyncEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/SyncEvent#browser_compatibility>_
