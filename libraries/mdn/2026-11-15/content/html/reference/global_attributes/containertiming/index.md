---
title: "`containertiming` HTML global attribute"
short-title: containertiming
slug: Web/HTML/Reference/Global_attributes/containertiming
page-type: html-attribute
status:
  - experimental
browser-compat: html.global_attributes.containertiming
sidebar: htmlsidebar
---

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

The **`containertiming`** [global attribute](/en-US/docs/Web/HTML/Reference/Global_attributes) marks an element as a _container root_, for which `PerformanceContainerTiming` entries can be observed by `PerformanceObserver` objects using the `"container"` type.

Any paints to new areas inside the container root's subtree contribute to the container's timing (content painted inside the container root itself is excluded, as are repaints to already painted areas).
Timing entries are reported only until the user scrolls or interacts with the page.
Descendant subtrees can be excluded from a container's timing using the [`containertimingignore`](/en-US/docs/Web/HTML/Reference/Global_attributes/containertimingignore) attribute.
For more details, see the `PerformanceContainerTiming` interface.

In the DOM, this attribute is reflected as `HTMLElement.containerTiming`.

## Value

A string that identifies the container.
This is returned in `PerformanceContainerTiming.identifier`.

## Examples

### Marking a container root

This example marks two elements as container roots, identified as `"hero"` and `"product-list"`.

```html
<section containertiming="hero">
  <h1>Welcome</h1>
  <img src="hero.jpg" alt="" />
</section>

<div containertiming="product-list">
  <!-- product cards -->
</div>
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `html.global_attributes.containertiming`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/containertiming#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `html.global_attributes.containertiming`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/containertiming#browser_compatibility>_

## See also

- [`containertimingignore`](/en-US/docs/Web/HTML/Reference/Global_attributes/containertimingignore)
- `PerformanceContainerTiming`
- `HTMLElement.containerTiming`
