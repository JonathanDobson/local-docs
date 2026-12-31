---
title: "PopStateEvent: state property"
short-title: state
slug: Web/API/PopStateEvent/state
page-type: web-api-instance-property
browser-compat: api.PopStateEvent.state
---

The **`state`** read-only property of the `PopStateEvent` interface represents the state stored when the event was created.

Practically it is a value provided by the call to `history.pushState()` or `history.replaceState()`

## Value

An object, or `null`.

## Examples

The code below logs the value of `state` when using the
`pushState()` method to push a value to the history.

```js
// Log the state of
addEventListener("popstate", (event) => {
  console.log("State received: ", event.state);
});

// Now push something on the stack
history.pushState({ name: "Example" }, "pushState example", "page1.html");
history.pushState(
  { name: "Another example" },
  "pushState example",
  "page1.html",
);
```

This will log:

```plain
State received: { name: "Example" }
State received: { name: "Another example" }
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PopStateEvent.state`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PopStateEvent/state#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PopStateEvent.state`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PopStateEvent/state#browser_compatibility>_

## See also

- `PopStateEvent()` constructor
- `History.state`
