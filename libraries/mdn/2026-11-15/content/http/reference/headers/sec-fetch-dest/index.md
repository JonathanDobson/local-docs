---
title: Sec-Fetch-Dest header
short-title: Sec-Fetch-Dest
slug: Web/HTTP/Reference/Headers/Sec-Fetch-Dest
page-type: http-header
browser-compat: http.headers.Sec-Fetch-Dest
sidebar: http
---

The HTTP **`Sec-Fetch-Dest`** [fetch metadata request header](/en-US/docs/Web/HTTP/Guides/Fetch_metadata) indicates the request's _destination_.
That is the initiator of the original fetch request, which is where (and how) the fetched data will be used.

This allows servers to determine whether to service a request based on whether it is appropriate for how it is _expected_ to be used. For example, a request with an `audio` destination should request audio data, not some other type of resource (for example, a document that includes sensitive user information).

The header is only included in requests to [potentially trustworthy URLs](/en-US/docs/Web/Security/Defenses/Secure_Contexts#potentially_trustworthy_urls).

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>Fetch Metadata Request Header</td>
    </tr>
    <tr>
      <th scope="row">Forbidden request header</th>
      <td>Yes (<code>Sec-</code> prefix)</td>
    </tr>
    <tr>
      <th scope="row">
        CORS-safelisted request header
      </th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Sec-Fetch-Dest: audio
Sec-Fetch-Dest: audioworklet
Sec-Fetch-Dest: document
Sec-Fetch-Dest: embed
Sec-Fetch-Dest: empty
Sec-Fetch-Dest: fencedframe
Sec-Fetch-Dest: font
Sec-Fetch-Dest: frame
Sec-Fetch-Dest: iframe
Sec-Fetch-Dest: image
Sec-Fetch-Dest: json
Sec-Fetch-Dest: manifest
Sec-Fetch-Dest: object
Sec-Fetch-Dest: paintworklet
Sec-Fetch-Dest: report
Sec-Fetch-Dest: script
Sec-Fetch-Dest: serviceworker
Sec-Fetch-Dest: sharedworker
Sec-Fetch-Dest: style
Sec-Fetch-Dest: text
Sec-Fetch-Dest: track
Sec-Fetch-Dest: video
Sec-Fetch-Dest: webidentity
Sec-Fetch-Dest: worker
Sec-Fetch-Dest: xslt
```

Servers should ignore this header if it contains any other value.

## Directives

> [!NOTE]
> These directives correspond to the values returned by `Request.destination`.

- `audio`
  - : The destination is audio data. This might originate from an HTML `<audio>` tag.
- `audioworklet`
  - : The destination is data being fetched for use by an audio worklet. This might originate from a call to `audioWorklet.addModule()`.
- `document`
  - : The destination is a document (HTML or XML), and the request is the result of a user-initiated top-level navigation (e.g., resulting from a user clicking a link).
- `embed`
  - : The destination is embedded content. This might originate from an HTML `<embed>` tag.
- `empty`
  - : The destination is the empty string. This is used for destinations that do not have their own value. For example: `fetch()`, `navigator.sendBeacon()`, `EventSource`, `XMLHttpRequest`, `WebSocket`, etc.
- `fencedframe` _(experimental)_
  - : The destination is a [fenced frame](/en-US/docs/Web/API/Fenced_frame_API).
- `font`
  - : The destination is a font. This might originate from CSS `@font-face`.
- `frame`
  - : The destination is a frame. This might originate from an HTML `<frame>` tag.
- `iframe`
  - : The destination is an iframe. This might originate from an HTML `<iframe>` tag.
- `image`
  - : The destination is an image. This might originate from an HTML `<img>`, SVG `<image>`, CSS `background-image`, CSS `cursor`, CSS `list-style-image`, etc.
- `json`
  - : The destination is JSON. This might originate from a JavaScript [`import with { type: "json" }`](/en-US/docs/Web/JavaScript/Reference/Statements/import/with#json_modules_type_json).
- `manifest`
  - : The destination is a manifest. This might originate from an HTML [\<link rel=manifest>](/en-US/docs/Web/HTML/Reference/Attributes/rel/manifest).
- `object`
  - : The destination is an object. This might originate from an HTML `<object>` tag.
- `paintworklet`
  - : The destination is a paint worklet. This might originate from a call to `CSS.PaintWorklet.addModule()`.
- `report`
  - : The destination is a report (for example, a content security policy report).
- `script`
  - : The destination is a script. This might originate from an HTML `<script>` tag or a call to `WorkerGlobalScope.importScripts()`.
- `serviceworker`
  - : The destination is a service worker. This might originate from a call to `navigator.serviceWorker.register()`.
- `sharedworker`
  - : The destination is a shared worker. This might originate from a `SharedWorker`.
- `style`
  - : The destination is a style. This might originate from an HTML `<link rel=stylesheet>`, a CSS `@import`, or a JavaScript [`import with { type: "css" }`](/en-US/docs/Web/JavaScript/Reference/Statements/import/with#css_modules_type_css).
- `text`
  - : The destination is plain text. This might originate from a JavaScript [`import with { type: "text" }`](/en-US/docs/Web/JavaScript/Reference/Statements/import/with#text_modules_type_text).
- `track`
  - : The destination is an HTML text track. This might originate from an HTML `<track>` tag.
- `video`
  - : The destination is video data. This might originate from an HTML `<video>` tag.
- `webidentity`
  - : The destination is an endpoint associated with verifying user identify. For example, it is used in the [FedCM API](/en-US/docs/Web/API/FedCM_API) to verify the authenticity of identity provider (IdP) endpoints, guarding against CSRF attacks.
- `worker`
  - : The destination is a `Worker`.
- `xslt`
  - : The destination is an XSLT transform.

## Examples

### Using Sec-Fetch-Dest

A cross-site request generated by an `<img>` element would result in a request with the following HTTP request headers (note that the destination is `image`):

```http
Sec-Fetch-Dest: image
Sec-Fetch-Mode: no-cors
Sec-Fetch-Site: cross-site
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Sec-Fetch-Dest`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Dest#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Sec-Fetch-Dest`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Dest#browser_compatibility>_

## See also

- `Sec-Fetch-Mode`, `Sec-Fetch-Site`, `Sec-Fetch-User` fetch metadata request headers
- [Protect your resources from web attacks with Fetch Metadata](https://web.dev/articles/fetch-metadata) (web.dev)
- [Fetch Metadata Request Headers playground](https://secmetadata.appspot.com/) (secmetadata.appspot.com)
