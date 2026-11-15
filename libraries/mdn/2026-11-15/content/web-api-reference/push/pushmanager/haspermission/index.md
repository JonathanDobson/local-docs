---
title: "PushManager: hasPermission() method"
short-title: hasPermission()
slug: Web/API/PushManager/hasPermission
page-type: web-api-instance-method
status:
  - deprecated
  - non-standard
browser-compat: api.PushManager.hasPermission
---

> **Non-standard:** this feature is not on a standards track.

> **Note:** This feature is available in Web Workers.

The **`PushManager.hasPermission()`** method of the `PushManager` interface returns a `Promise` that resolves to the `PushPermissionStatus` of the requesting webapp, which will be one of `granted`, `denied`, or `default`.

> [!NOTE]
> This feature has been superseded by the `PushManager.permissionState()` method.

## Syntax

```js-nolint
hasPermission()
```

### Parameters

None.

### Return value

A `Promise` that resolves to the `PushPermissionStatus`.

## Examples

```js
// TBD
```

## Specifications

This feature is not part of any specification anymore. It is no longer on track to become a standard.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PushManager.hasPermission`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushManager/hasPermission#browser_compatibility>_
