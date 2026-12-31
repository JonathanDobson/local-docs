---
title: "`virtualkeyboardpolicy` HTML global attribute"
short-title: virtualkeyboardpolicy
slug: Web/HTML/Reference/Global_attributes/virtualkeyboardpolicy
page-type: html-attribute
status:
  - experimental
browser-compat: html.global_attributes.virtualkeyboardpolicy
sidebar: htmlsidebar
---

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

The **`virtualkeyboardpolicy`** [global attribute](/en-US/docs/Web/HTML/Reference/Global_attributes) is an enumerated attribute. When specified on an element that the element's content is editable (for example, it is an `<input>` or `<textarea>` element, or an element with the [`contenteditable`](/en-US/docs/Web/HTML/Reference/Global_attributes/contenteditable) attribute set), it controls the on-screen virtual keyboard behavior on devices such as tablets, mobile phones, or other devices where a hardware keyboard may not be available.

The attribute must take one of the following values:

- `auto` or an _empty string_, which automatically shows the virtual keyboard when the element is focused or tapped.
- `manual`, which decouples focus and tap on the element from the virtual keyboard's state.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `html.global_attributes.virtualkeyboardpolicy`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/virtualkeyboardpolicy#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `html.global_attributes.virtualkeyboardpolicy`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/virtualkeyboardpolicy#browser_compatibility>_

## See also

- All [global attributes](/en-US/docs/Web/HTML/Reference/Global_attributes)
- `HTMLElement.contentEditable` and `HTMLElement.isContentEditable`
- The VirtualKeyboard API
