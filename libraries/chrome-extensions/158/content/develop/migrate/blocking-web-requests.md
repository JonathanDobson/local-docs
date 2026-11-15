---
title: "Replace blocking web request listeners"
source: https://developer.chrome.com/docs/extensions/develop/migrate/blocking-web-requests
---

# Replace blocking web request listeners

> [!NOTE]
> **Note:** Manifest V3 is supported generally in Chrome 88 or later. For extension features added in later Chrome versions, see the [API reference documentation](https://developer.chrome.com/docs/extensions/reference) for support information. If your extension requires a specific API, you can specify [a minimum chrome version](https://developer.chrome.com/docs/extensions/mv3/manifest/minimum_chrome_version) in the manifest file.

Manifest V3 changes how extensions handle modification of network requests. Instead of intercepting network requests and altering them at runtime with `browser.webRequest`, your extension specifies rules that describe actions to perform when a given set of conditions is met. Do this using the [Declarative Net Request API](https://developer.chrome.com/docs/extensions/reference/declarativeNetRequest).

The Web Request API and the Declarative Net Request APIs are significantly different. Instead of replacing one function call with another, you need to rewrite your code in terms of use cases. This section walks you through that process.

You don't need to make these changes if your extension is installed by policy. For policy installed extensions, the `webRequestBlocking` permission is still available in Manifest V3.

This is the second of three sections describing changes needed for code that is not part of the extension service worker. It describes converting blocking web requests, used by Manifest V2, to declarative net requests, used by Manifest V3. The other two sections cover [updating your code](https://developer.chrome.com/docs/extensions/develop/migrate/api-calls.md.txt) needed for migrating to Manifest V3 and [improving security](https://developer.chrome.com/docs/extensions/develop/migrate/improve-security.md.txt).

## Introduction

In Manifest V2, blocking web requests could significantly degrade both the performance of extensions and the performance of pages they work with. The [`webRequest` namespace](https://developer.chrome.com/docs/extensions/reference/api/webRequest.md.txt) supports nine potentially blocking events, each of which takes an unlimited number of event handlers. To make matters worse, each web page is potentially blocked by multiple extensions, and the permissions required for this are invasive. Manifest V3 guards against this problem by replacing callbacks with declarative rules.

## Update permissions

Make the following changes to the [`"permissions"`](https://developer.chrome.com/docs/extensions/mv3/declare_permissions) field in your `manifest.json`.

- Remove the `"webRequest"` permission if you no longer need to observe network requests.
- Move Match Patterns from `"permissions"` to `"host_permissions"`.

You will need to add other permissions, depending on your use case. Those permissions are described with the use case they support.

## Create declarative net request rules

Creating declarative net request rules requires adding a `"declarative_net_request"` object to your `manifest.json`. The `"declarative_net_request"` block contains an array of `"rule_resource"` objects that point to a rule file. The rule file contains an array of objects specifying an action and the conditions in which those actions are invoked.

> [!NOTE]
> **Note:** A full explanation of the declarativeNetRequest API is longer than we can provide here. A few use cases are shown below, but are truncated for brevity. For a description of how to use the declarativeNetRequest API, visit [its reference page](https://developer.chrome.com/docs/extensions/reference/api/declarativeNetRequest.md.txt).

## Common use cases

The following sections describe common use cases for declarative net requests. The instructions below provide only a brief outline. More information about all of the information here is described in the API reference under [`browser.declarativeNetRequest`](https://developer.chrome.com/docs/extensions/reference/api/declarativeNetRequest.md.txt)

### Block a single URL

A common use case in Manifest V2 was to block web requests using the `onBeforeRequest` event in the background script.
Manifest V2 background script

```javascript
browser.webRequest.onBeforeRequest.addListener((e) => {
    return { cancel: true };
}, { urls: ["https://www.example.com/*"] }, ["blocking"]);
```

For Manifest V3, create a new `declarativeNetRequest` rule using the `"block"` action type. Notice the `"condition"` object in the example rule. Its `"urlFilter"` replaces the `urls` option passed to the `webRequest` listener. A `"resourceTypes"` array specifies the category of resources to block. This example blocks only the main HTML page, but you could, for example, block only fonts.
Manifest V3 rule file

```json
[
  {
    "id" : 1,
    "priority": 1,
    "action" : { "type" : "block" },
    "condition" : {
      "urlFilter" : "||example.com",
      "resourceTypes" : ["main_frame"]
    }
  }
]
```

To make this work, you'll need to update the extension's permissions. In the `manifest.json` replace the `"webRequestBlocking"` permission with the `"declarativeNetRequest"` permission. Notice that the URL is removed from the `"permissions"` field because blocking content doesn't require host permissions. As shown above, the rule file specifies the host or hosts that a declarative net request applies to.

If you want to try this, the code below is [available in our samples repo](https://github.com/GoogleChrome/chrome-extensions-samples/tree/main/api-samples/declarativeNetRequest/url-blocker).
Manifest V2

```json
  "permissions": [
    "webRequestBlocking",
    "https://*.example.com/*"
  ]
```
Manifest V3

```json
  "permissions": [
    "declarativeNetRequest",
  ]
```

### Redirect multiple URLs

Another common use case in Manifest V2 was to use the `BeforeRequest` event to redirect web requests.
Manifest V2 background script

```javascript
browser.webRequest.onBeforeRequest.addListener((e) => {
    console.log(e);
    return { redirectUrl: "https://developer.chrome.com/docs/extensions/mv3/intro/" };
  }, { 
    urls: [
      "https://developer.chrome.com/docs/extensions/mv2/"
    ]
  }, 
  ["blocking"]
);
```

For Manifest V3, use the `"redirect"` action type. As before, `"urlFilter"` replaces the `url` option passed to the `webRequest` listener. Notice that for this example, the rule file's `"action"` object contains a `"redirect"` field containing the URL to return instead of the URL being filtered.
Manifest V3 rule file

```json
[
  {
    "id" : 1,
    "priority": 1,
    "action": {
      "type": "redirect",
      "redirect": { "url": "https://developer.chrome.com/docs/extensions/mv3/intro/" }
    },
    "condition": {
      "urlFilter": "https://developer.chrome.com/docs/extensions/mv2/",
      "resourceTypes": ["main_frame"]
    }
  }
]
```

This scenario also requires changes to the extension's permissions. As before, replace the `"webRequestBlocking"` permission with the `"declarativeNetRequest"` permission. The URLs are again moved from the `manifest.json` to a rule file. Notice that redirecting also requires the `"declarativeNetRequestWithHostAccess"` permission in addition to the host permission.

If you want to try this, the code below is [available in our samples repo](https://github.com/GoogleChrome/chrome-extensions-samples/tree/main/api-samples/declarativeNetRequest/url-redirect).
Manifest V2

```json
  "permissions": [
    "webRequestBlocking",
    "https://developer.chrome.com/docs/extensions/*",
    "https://developer.chrome.com/docs/extensions/reference"
  ]
```
Manifest V3

```json
  "permissions": [
    "declarativeNetRequestWithHostAccess"
  ],
  "host_permissions": [
    "https://developer.chrome.com/*"
  ]
```

### Block cookies

In Manifest V2, blocking cookies requires intercepting the web request headers before they're sent and removing a specific one.
Manifest V2 background script

```javascript
browser.webRequest.onBeforeSendHeaders.addListener(
  function(details) {
    removeHeader(details.requestHeaders, 'cookie');
    return {requestHeaders: details.requestHeaders};
  },
  // filters
  {urls: ['https://*/*', 'http://*/*']},
  // extraInfoSpec
  ['blocking', 'requestHeaders', 'extraHeaders']);
```

Manifest V3 also does this with a rule in a rule file. This time the action type is `"modifyHeaders"`. The file takes an array of `"requestHeaders"` objects specifying the headers to modify and how to modify them. Notice that the `"condition"` object only contains a `"resourceTypes"` array. It supports the same values as the previous examples.

If you want to try this, the code below is [available in our samples repo](https://github.com/GoogleChrome/chrome-extensions-samples/tree/main/api-samples/declarativeNetRequest/no-cookies).
Manifest V3 manifest.json

```json
[
  {
    "id": 1,
    "priority": 1,
    "action": {
      "type": "modifyHeaders",
      "requestHeaders": [
        { "header": "cookie", "operation": "remove" }
      ]
    },
    "condition": {
      "urlFilter": "|*?no-cookies=1",
      "resourceTypes": ["main_frame"]
    }
  }
]
```

This scenario also requires changes to the extension's permissions. As before, replace the `"webRequestBlocking"` permission with the `"declarativeNetRequest"` permission.
Manifest V2

```json
  "permissions": [
    "webRequest",
    "webRequestBlocking",
    "https://*/*",
    "http://*/*"
  ],
```
Manifest V3

```json
  "permissions": [
    "declarativeNetRequest",
  ],
  "host_permissions": [
    ""
  ]
```
