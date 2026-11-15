---
title: "Update the manifest"
source: https://developer.chrome.com/docs/extensions/develop/migrate/manifest
---

# Update the manifest

Convert a V2 manifest to a V3 manifest

> [!NOTE]
> **Note:** Manifest V3 is supported generally in Chrome 88 or later. For extension features added in later Chrome versions, see the [API reference documentation](https://developer.chrome.com/docs/extensions/reference) for support information. If your extension requires a specific API, you can specify [a minimum chrome version](https://developer.chrome.com/docs/extensions/mv3/manifest/minimum_chrome_version) in the manifest file.

The `manifest.json` file requires a slightly different format for Manifest V3 than for Manifest V2. This page describes changes that only affect the `manifest.json` file. But many of the changes to scripts and pages also require changes to the manifest. Those changes are covered with the migration tasks that require them.

## Change the manifest version number

Change the value of the `"manifest_version"` field from 2 to 3.
Manifest V2

```json
{
  ...
  "manifest_version": 2
  ...
}
```
Manifest V3

```json
{
  ...
  "manifest_version": 3
  ...
}
```

## Update host permissions

Host permissions in Manifest V3 are a separate field; you don't specify them in `"permissions"` or in `"optional_permissions"`.

[Content scripts](https://developer.chrome.com/docs/extensions/mv3/content_scripts#static-declarative) remain under `"content_scripts.matches"`. See [Inject with static declarations](https://developer.chrome.com/docs/extensions/mv3/content_scripts#static-declarative) for information on `"content_scripts.matches"`.
Manifest V2

```json
{
  ...
  "permissions": [
    "tabs",
    "bookmarks",
    "https://www.blogger.com/"
  ],
  "optional_permissions": [
    "unlimitedStorage",
    "*://*/*"
  ]
  ...
}
```
Manifest V3

```json
{
  ...
  "permissions": [
    "tabs",
    "bookmarks"
  ],
  "optional_permissions": [
    "unlimitedStorage"
  ],
  "host_permissions": [
    "https://www.blogger.com/"
  ],
  "optional_host_permissions": [
    "*://*/*"
  ]
  ...
}
```

## Update web accessible resources

Web accessible resources are files inside an extension that can be accessed by web pages or other extensions. As implemented in Manifest V2, the `"web_accessible_resources"` field made extensions detectable by websites and attackers if the extension chose to expose resources. This created opportunities for fingerprinting or unintentional resource access.

Manifest V3 limits exposure by restricting which web sites and extensions can access resources in your extension. Instead of providing a list of files as before, you now provide an *array of objects*, each of which maps a set of resources to a set of URLs or extension IDs.

The example below compares web accessible resources between Manifest V2 and Manifest V3. In Manifest V2, the specified resources were accessible to all web sites by default. In the Manifest V3 code shown below, these resources are only available to `https://example.com`, while only certain images are available to all web sites.

For more information, see [Web accessible resources](https://developer.chrome.com/docs/extensions/mv3/manifest/web_accessible_resources) and [Match patterns](https://developer.chrome.com/docs/extensions/mv3/match_patterns).
Manifest V2

```json
{
  ...
  "web_accessible_resources": [
    "images/*",
    "style/extension.css",
    "script/extension.js"
  ],
  ...
}
```
Manifest V3

```json
{
  ...
    "web_accessible_resources": [
    {
      "resources": [
        "images/*"
      ],
      "matches": [
        "*://*/*"
      ]
    },
    {
      "resources": [
        "style/extension.css",
        "script/extension.js"
      ],
      "matches": [
        "https://example.com/*"
      ]
    }
  ],
  ...
}
```
