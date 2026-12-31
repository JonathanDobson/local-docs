---
title: "`<rt>` HTML ruby text element"
short-title: <rt>
slug: Web/HTML/Reference/Elements/rt
page-type: html-element
browser-compat: html.elements.rt
sidebar: htmlsidebar
---

The **`<rt>`** [HTML](/en-US/docs/Web/HTML) element specifies the ruby text component of a ruby annotation, which is used to provide pronunciation, translation, or transliteration information for East Asian typography. The `<rt>` element must always be contained within a `<ruby>` element.

```html interactive-example
<ruby>
  漢 <rp>(</rp><rt>kan</rt><rp>)</rp> 字 <rp>(</rp><rt>ji</rt><rp>)</rp>
</ruby>
```

```css interactive-example
ruby {
  font-size: 2em;
}
```

## Attributes

This element only includes the [global attributes](/en-US/docs/Web/HTML/Reference/Global_attributes).

## Examples

### Using ruby annotations

This example provides Romaji transliteration for the kanji characters within the `<ruby>` element:

```html
<ruby> 漢 <rt>Kan</rt> 字 <rt>ji</rt> </ruby>
```

```css hidden
body {
  font-size: 22px;
}
```

#### Result

See the `<ruby>` element for more examples.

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
        <a href="/en-US/docs/Web/HTML/Guides/Content_categories#phrasing_content"
          >Phrasing content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>
        The end tag may be omitted if the <code>&#x3C;rt></code> element is
        immediately followed by an <code>&#x3C;rt></code> or
        `<rp>` element, or if there is no more content in
        the parent element
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>A `<ruby>` element.</td>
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
      <td>Any</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>`HTMLElement`</td>
    </tr>
  </tbody>
</table>

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `html.elements.rt`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/rt#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `html.elements.rt`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/rt#browser_compatibility>_

## See also

- `<ruby>`
- `<rp>`
- `<rb>`
- `<rtc>`
- `text-transform: full-size-kana`
- [CSS ruby layout](/en-US/docs/Web/CSS/Guides/Ruby_layout) module
