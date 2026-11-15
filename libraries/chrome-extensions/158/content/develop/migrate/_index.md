---
title: "Migrate to Manifest V3"
source: https://developer.chrome.com/docs/extensions/develop/migrate
---

# Migrate to Manifest V3

A guide to converting Manifest V2 extensions to Manifest V3 extensions.

> [!NOTE]
> **Note:** Manifest V3 is supported generally in Chrome 88 or later. For extension features added in later Chrome versions, see the [API reference documentation](https://developer.chrome.com/docs/extensions/reference) for support information. If your extension requires a specific API, you can specify [a minimum chrome version](https://developer.chrome.com/docs/extensions/mv3/manifest/minimum_chrome_version) in the manifest file.

This section helps you upgrade an extension from Manifest V2 to Manifest V3, the newest version of the Chrome Extensions platform. Migration work is broadly divided into the following categories. To help you track your work, we've provided a [checklist](https://developer.chrome.com/docs/extensions/develop/migrate/checklist.md.txt) summarizing the contents of these documents. You can access the content using the checklist, or dive into the content. Both paths end with an upgraded extension.

- [Update the manifest](https://developer.chrome.com/docs/extensions/develop/migrate/manifest.md.txt)---The `manifest.json` must be specific to V3. Changes that can be made on their own are described in this section. Manifest changes related to code are described with the code changes they support.
- [Migrate to a service worker](https://developer.chrome.com/docs/extensions/develop/migrate/to-service-workers.md.txt)---A service worker replaces the extension's background or event page to ensure that background code stays off the main thread where it can hurt performance. This change also requires moving DOM, window, and certain extension API calls into offscreen documents.
- [Update API calls](https://developer.chrome.com/docs/extensions/develop/migrate/api-calls.md.txt)---Some API calls need to be replaced with more modern equivalents.
- [Replace blocking web request listeners](https://developer.chrome.com/docs/extensions/develop/migrate/blocking-web-requests.md.txt)---Blocking or modifying network requests in Manifest V2 could significantly degrade performance and require excessive access to sensitive user data. The Declarative Net Request API allows extensions to block or modify web content with fewer permissions and without hindering performance.
- [Improve extension security](https://developer.chrome.com/docs/extensions/develop/migrate/improve-security.md.txt)---Manifest V3 improves extension security in several ways. Besides an enhanced content security policy, support is removed for remotely hosted code and execution of arbitrary strings.
- [Publish your extension](https://developer.chrome.com/docs/extensions/develop/migrate/publish-mv3.md.txt)---This section describes how to release your Manifest V3 extension in stages to ensure it works as expected by testing it with a limited audience first.

We also have an [Extension Manifest Converter](https://github.com/GoogleChromeLabs/extension-manifest-converter). It does not do everything for you, but it will get you started. The converter's README describes what the tool changes.

## Keep the current set of features

To reduce the chances of unexpected issues or bugs, we recommend not adding new functionality when migrating. For instance, adding a feature that requires new permissions may [trigger a permission warning](https://developer.chrome.com/docs/extensions/develop/concepts/permission-warnings.md.txt), which will disable your extension until the user accepts the new permissions. See [Permission warning best practices](https://developer.chrome.com/docs/extensions/develop/concepts/permission-warnings.md.txt) to learn of other ways to add permissions without displaying a warning.

Manifest V3 is supported generally in Chrome 88 or later. When updating API calls, you may find that replacement features may not have landed in Chrome until after version 88. The [API reference pages](https://developer.chrome.com/docs/extensions/reference/api.md.txt) contain support information for individual API members. If you discover that you need one of these features, you can specify a [minimum chrome version](https://developer.chrome.com/docs/extensions/reference/manifest/minimum-chrome-version.md.txt) in the manifest file.

## New extension platform features

Since the release of Manifest V3, we've continued to [add new features](https://developer.chrome.com/docs/extensions/whats-new.md.txt), many of which are usable in both Manifest V2 and Manifest V3. You are not required to use them when converting; however, when they replace older features, you should prefer them to the features they replace and expect that the replaced features will eventually be deprecated and removed.
