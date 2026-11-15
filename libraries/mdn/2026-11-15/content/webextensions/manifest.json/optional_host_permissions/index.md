---
title: optional_host_permissions
slug: Mozilla/Add-ons/WebExtensions/manifest.json/optional_host_permissions
page-type: webextension-manifest-key
browser-compat: webextensions.manifest.optional_host_permissions
sidebar: addonsidebar
---

<table class="fullwidth-table standard-table">
  <tbody>
    <tr>
      <th scope="row">Type</th>
      <td><code>Array</code></td>
    </tr>
    <tr>
      <th scope="row">Mandatory</th>
      <td>No</td>
    </tr>
    <tr>
      <th scope="row">Manifest version</th>
      <td>3 or higher</td>
    </tr>
    <tr>
      <th scope="row">Example</th>
      <td>
        <pre class="brush: json">
"optional_host_permissions": [
  "*://developer.mozilla.org/*",
  "*://*.example.org/*"
]</pre
        >
      </td>
    </tr>
  </tbody>
</table>

Use the `optional_host_permissions` key to enable runtime requests for access (access granted by the user after your extension has been installed) for the APIs in your extension that read or modify host data, such as `cookies`, `webRequest`, and `tabs`. This key is an array of strings.

See [`host_permissions`](/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/host_permissions) for more information on defining hosts.

Use the `permissions` API to request an optional host permission at runtime. Requesting a host permission may present the user with a dialog asking whether they want to grant the permission to your extension.

> [!NOTE]
> [Users may opt in or out of optional host permissions](https://support.mozilla.org/en-US/kb/manage-optional-permissions-extensions) from the extension's **Permissions** tab in the Firefox Add-ons Manager. Extensions that use optional host permissions can check for the permissions granted by the user with `permissions.getAll()` and listen for `permissions.onAdded` and `permissions.onRemoved` to know when a user grants or revokes permissions.

## Example

```json
 "optional_host_permissions": ["*://developer.mozilla.org/*"]
```

Enables your extension to make a runtime request for privileged access to pages under `developer.mozilla.org`.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.manifest.optional_host_permissions`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/optional_host_permissions#browser_compatibility>_
