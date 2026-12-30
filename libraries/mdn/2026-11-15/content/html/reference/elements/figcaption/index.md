---
title: "`<figcaption>` HTML figure caption element"
short-title: <figcaption>
slug: Web/HTML/Reference/Elements/figcaption
page-type: html-element
browser-compat: html.elements.figcaption
sidebar: htmlsidebar
---

The **`<figcaption>`** [HTML](/en-US/docs/Web/HTML) element represents a caption or legend describing the rest of the contents of its parent `<figure>` element, providing the `<figure>` an accessible name.

```html interactive-example
<figure>
  <img
    src="/shared-assets/images/examples/elephant.jpg"
    alt="Elephant at sunset" />
  <figcaption>An elephant at sunset</figcaption>
</figure>
```

```css interactive-example
figure {
  border: thin silver solid;
  display: flex;
  flex-flow: column;
  padding: 5px;
  max-width: 220px;
  margin: auto;
}

img {
  max-width: 220px;
  max-height: 150px;
}

figcaption {
  background-color: #222222;
  color: white;
  font: italic smaller sans-serif;
  padding: 3px;
  text-align: center;
}
```

## Attributes

This element only includes the [global attributes](/en-US/docs/Web/HTML/Reference/Global_attributes).

## Examples

Please see the `<figure>` page for examples on `<figcaption>`.

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="/en-US/docs/Web/HTML/Guides/Content_categories"
          >Content categories</a
        >
      </th>
      <td>None.</td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="/en-US/docs/Web/HTML/Guides/Content_categories#flow_content"
          >Flow content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        A `<figure>` element; the
        <code>&#x3C;figcaption></code> element must be its first or last child.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role"
          >No corresponding role</a
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <a href="/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/group_role"><code>group</code></a>, <a href="/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role"><code>none</code></a>,
        <a href="/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/presentation_role"><code>presentation</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>`HTMLElement`</td>
    </tr>
  </tbody>
</table>

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `html.elements.figcaption`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/figcaption#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `html.elements.figcaption`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/figcaption#browser_compatibility>_

## See also

- The `<figure>` element.
