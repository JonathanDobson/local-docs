---
title: contextualIdentities
slug: Mozilla/Add-ons/WebExtensions/API/contextualIdentities
page-type: webextension-api
browser-compat: webextensions.api.contextualIdentities
sidebar: addonsidebar
---

Work with contextual identities: list, create, remove, and update contextual identities.

"Contextual identities", also known as "containers", are a browser feature that lets users assume multiple identities when browsing the web, and maintain some separation between these identities. For example, a user might consider their "work identity" separate from their "personal identity", and not want to share cookies between these two contexts.

With the contextual identities feature, each contextual identity has a name, a color, and an icon. New tabs can be assigned to an identity, and the name, icon, and color appears in the address bar. Internally, each identity gets a cookie store that is not shared with other tabs. This cookie store is identified by the `cookieStoreId` in this and other APIs.

![A link context menu with the Open Link in New Container Tab submenu highlighted. The submenu shows personal, work, banking, and shopping contextual identities.](containers.png)

Contextual identities are an experimental feature in Firefox and are only enabled by default in Firefox Nightly. To enable them in other versions of Firefox, set the `privacy.userContext.enabled` preference to `true`. Note that although contextual identities are available in Firefox for Android, there's no UI to work with them in this version of the browser.

Before Firefox 57, the `contextualIdentities` API is only available if the contextual identities feature is itself enabled. If an extension tried to use the `contextualIdentities` API without the feature being enabled, then method calls would resolve their promises with `false`.

From Firefox 57 onwards, if an extension that uses the `contextualIdentities` API is installed, then the contextual identities feature will be enabled automatically. Note though that it's still possible for the user to disable the feature using the "privacy.userContext.enabled" preference. If this happens, then `contextualIdentities` method calls will reject their promises with an error message.

See [Work with contextual identities](/en-US/docs/Mozilla/Add-ons/WebExtensions/Work_with_contextual_identities) for more information.

Contextual identities are not supported in any other browsers.

To use this API you need to include the "contextualIdentities" and "cookies" [permissions](/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/permissions) in your [manifest.json](/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json) file.

## Types

- `contextualIdentities.ContextualIdentity`
  - : Contains information about a contextual identity.

## Functions

- `contextualIdentities.create()`
  - : Creates a new contextual identity.
- `contextualIdentities.get()`
  - : Retrieves a contextual identity, given its cookie store ID.
- `contextualIdentities.getSupportedColors()`
  - : Returns the colors supported for contextual identities.
- `contextualIdentities.getSupportedIcons()`
  - : Returns the icons supported for contextual identities.
- `contextualIdentities.move()`
  - : Moves one or more contextual identities within the list of contextual identities.
- `contextualIdentities.query()`
  - : Retrieves all contextual identities, or all contextual identities with a particular name.
- `contextualIdentities.update()`
  - : Updates properties of an existing contextual identity.
- `contextualIdentities.remove()`
  - : Deletes a contextual identity.

## Events

- `contextualIdentities.onCreated`
  - : Fired when a contextual identity is created.
- `contextualIdentities.onRemoved`
  - : Fired when a contextual identity is removed.
- `contextualIdentities.onUpdated`
  - : Fired when one or more properties of a contextual identity is updated.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.contextualIdentities`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/contextualIdentities#browser_compatibility>_
