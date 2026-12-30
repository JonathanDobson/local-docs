---
title: Sec-GPC header
short-title: Sec-GPC
slug: Web/HTTP/Reference/Headers/Sec-GPC
page-type: http-header
browser-compat: http.headers.Sec-GPC
spec-urls: https://w3c.github.io/gpc/#the-sec-gpc-header-field-for-http-requests
sidebar: http
---

The HTTP **`Sec-GPC`** request header is part of the [Global Privacy Control](https://globalprivacycontrol.org/) (GPC) mechanism to indicate whether the user consents to a website or service selling or sharing their personal information with third parties.

The specification does not define how the user can withdraw or grant consent for website.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>Request header</td>
    </tr>
    <tr>
      <th scope="row">Forbidden request header</th>
      <td>Yes (<code>Sec-</code> prefix)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Sec-GPC: <preference>
```

## Directives

- `<preference>`
  - : A value of `1` means the user has indicated that they prefer their information not be shared with, or sold to, third parties.
    Otherwise, the header is not sent, which indicates that either the user has not made a decision or the user is okay with their information being shared with or sold to third parties.

## Examples

### Reading Global Privacy Control status from JavaScript

The user's GPC preference can also be read from JavaScript using the `Navigator.globalPrivacyControl` or `WorkerNavigator.globalPrivacyControl` property:

```js
navigator.globalPrivacyControl; // "false" or "true"
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Sec-GPC`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-GPC#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Sec-GPC`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-GPC#browser_compatibility>_

## See also

- `Navigator.globalPrivacyControl`
- `DNT` header
- `Tk` header
- [globalprivacycontrol.org](https://globalprivacycontrol.org/)
- [Do Not Track on Wikipedia](https://en.wikipedia.org/wiki/Do_Not_Track)
