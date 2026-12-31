---
title: "`containertimingignore` HTML global attribute"
short-title: containertimingignore
slug: Web/HTML/Reference/Global_attributes/containertimingignore
page-type: html-attribute
status:
  - experimental
browser-compat: html.global_attributes.containertimingignore
sidebar: htmlsidebar
---

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

The **`containertimingignore`** [global attribute](/en-US/docs/Web/HTML/Reference/Global_attributes) is a boolean attribute that excludes an element and its descendants from contributing to the timing of any ancestor element marked with [`containertiming`](/en-US/docs/Web/HTML/Reference/Global_attributes/containertiming).
For more details, see the `PerformanceContainerTiming` interface.

In the DOM, this attribute is reflected as `HTMLElement.containerTimingIgnore`.

## Examples

### Excluding a subtree from a container's timing

In this example, the `<div>` and its contents are excluded from the `"hero"` container's timing, while the image still contributes to it.

```html
<section containertiming="hero">
  <img src="hero.jpg" alt="" />
  <div containertimingignore>
    <!-- content painted here does not count toward the "hero" container's timing -->
  </div>
</section>
```

For examples of how to use the Container Timing API to get timing information, see `PerformanceContainerTiming`.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `html.global_attributes.containertimingignore`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/containertimingignore#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `html.global_attributes.containertimingignore`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/containertimingignore#browser_compatibility>_

## See also

- [`containertiming`](/en-US/docs/Web/HTML/Reference/Global_attributes/containertiming)
- `PerformanceContainerTiming`
- `HTMLElement.containerTimingIgnore`
