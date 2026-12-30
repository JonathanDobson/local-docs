---
title: Proxy-Authorization header
short-title: Proxy-Authorization
slug: Web/HTTP/Reference/Headers/Proxy-Authorization
page-type: http-header
spec-urls: https://httpwg.org/specs/rfc9110.html#field.proxy-authorization
sidebar: http
---

The HTTP **`Proxy-Authorization`** request header contains the credentials to authenticate a client with a proxy server, typically after the server has responded with a `407 Proxy Authentication Required` status with the `Proxy-Authenticate` header.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>Request header</td>
    </tr>
    <tr>
      <th scope="row">Forbidden request header</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Proxy-Authorization: <auth-scheme> <credentials>
```

## Directives

- `<auth-scheme>`
  - : A case-insensitive token indicating the [Authentication scheme](/en-US/docs/Web/HTTP/Guides/Authentication#authentication_schemes) used.
    Some of the more common types are [`Basic`](/en-US/docs/Web/HTTP/Guides/Authentication#basic_authentication_scheme), `Digest`, `Negotiate` and `AWS4-HMAC-SHA256`.
    IANA maintains a [list of authentication schemes](https://www.iana.org/assignments/http-authschemes), but there are other schemes offered by host services.
- `<credentials>`
  - : Credentials use for the authentication scheme.
    Generally, you will need to check the relevant specifications for the format.

> [!NOTE]
> See `Authorization` for more details.

## Examples

### Basic authentication

In `Basic` auth, credentials are sent in the format `<username>:<password>` (for example, `aladdin:opensesame`).
The resulting string is then [base64](/en-US/docs/Glossary/Base64) encoded (`YWxhZGRpbjpvcGVuc2VzYW1l`).

```http
Proxy-Authorization: Basic YWxhZGRpbjpvcGVuc2VzYW1l
```

> [!WARNING]
> Base64 encoding is reversible, and therefore offers no cryptographic security.
> This method can be considered equivalent to sending the credentials in clear text.
> HTTPS is always recommended when using authentication, but is even more so when using `Basic` authentication.

### Bearer authentication (auth token)

```http
Proxy-Authorization: Bearer kNTktNTA1My00YzLT1234
```

## Specifications

Specifications: <https://httpwg.org/specs/rfc9110.html#field.proxy-authorization>

## See also

- [HTTP authentication](/en-US/docs/Web/HTTP/Guides/Authentication)
- `Proxy-Authenticate`
- `WWW-Authenticate`
- `Authorization`
- `401`, `403`, `407`
