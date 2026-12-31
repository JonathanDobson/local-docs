---
title: '`rel="compression-dictionary"` HTML attribute value'
short-title: compression-dictionary
slug: Web/HTML/Reference/Attributes/rel/compression-dictionary
page-type: html-attribute-value
status:
  - experimental
browser-compat: html.elements.link.rel.compression-dictionary
sidebar: htmlsidebar
---

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

The **`compression-dictionary`** keyword for the [`rel`](/en-US/docs/Web/HTML/Reference/Elements/link#rel) attribute of the `<link>` element is a link that browsers can use to download a compression dictionary that can be used to compress future downloads for resources on this site so the download sizes of those resources are smaller than standard compression.

**Note:** if the website has a `Content-Security-Policy` header, the `connect-src` directive (or `default-src`, if `connect-src` is not set) must permit the location of the dictionary resource to avoid the request being blocked.

See the [Compression Dictionary Transport guide](/en-US/docs/Web/HTTP/Guides/Compression_dictionary_transport) for more information.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `html.elements.link.rel.compression-dictionary`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/compression-dictionary#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `html.elements.link.rel.compression-dictionary`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/compression-dictionary#browser_compatibility>_

## See also

- [Compression Dictionary Transport guide](/en-US/docs/Web/HTTP/Guides/Compression_dictionary_transport)
