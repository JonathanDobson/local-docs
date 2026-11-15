---
title: "Extensions / Manifest V3"
source: https://developer.chrome.com/docs/extensions/develop/migrate/what-is-mv3
---

# Extensions / Manifest V3

![](http://developer.chrome.com/static/images/mv3-timeline.png)  

### Manifest V3

Manifest V3 is the latest version of the extensions platform. We have made a number of changes to the available APIs and added a number of new features.  
[Migrate your extension](http://developer.chrome.com/docs/extensions/develop/migrate)

## Our Goals

Manifest V3 aims to be the first step in our platform vision to improve the privacy, security, and performance of extensions. Along with the platform changes, we are working to give users more understanding and control over what extensions are capable of. The changes will take several years to complete.

## What changes?

### [Moving to service workers](http://developer.chrome.com/docs/extensions/develop/migrate/to-service-workers)

Extensions in Manifest V2 had a long-lived background page that took up resources, even when an extension wasn't running. In Manifest V3, we have moved the background context to service workers, which run only when needed.  
[Learn more](http://developer.chrome.com/docs/extensions/develop/migrate/to-service-workers)  

### [No more remotely hosted code](http://developer.chrome.com/docs/extensions/develop/migrate/improve-security#remove-remote-code)

Manifest V3 removes the ability for an extension to use remotely hosted code, which presents security risks by allowing unreviewed code to be executed in extensions. With this change, an extension can only execute JavaScript that is included within its package and subject to review by the Chrome Web Store.  
[Learn more](http://developer.chrome.com/docs/extensions/develop/migrate/improve-security#remove-remote-code)  

### [Changes to network request modification](http://developer.chrome.com/docs/extensions/develop/migrate/blocking-web-requests)

We are deprecating the blocking version of the webRequest API. This required extensions to proxy all network traffic to provide filtering capabilities, which came at a performance and privacy cost. The new declarativeNetRequest API provides a safer alternative for many use cases.  
[Learn more](http://developer.chrome.com/docs/extensions/develop/migrate/blocking-web-requests)  

### [Other changes](http://developer.chrome.com/docs/extensions/develop/migrate/api-calls)

Manifest V3 also adds a number of new APIs and capabilities, improvements to the platform including support for promise-based methods, and more.  
[Learn more](http://developer.chrome.com/docs/extensions/develop/migrate/api-calls)

## Where to go from here?

### [Migrate](http://developer.chrome.com/docs/extensions/develop/migrate)

Learn to migrate your extension.  
[Get started](http://developer.chrome.com/docs/extensions/develop/migrate)  

### [Known issues](http://developer.chrome.com/docs/extensions/develop/migrate/known-issues)

See key platform gaps we closed as part of the transition.  
[Learn more](http://developer.chrome.com/docs/extensions/develop/migrate/known-issues)  

### [Checklist](http://developer.chrome.com/docs/extensions/develop/migrate/checklist)

See a checklist of changes for migration.  
[Learn more](http://developer.chrome.com/docs/extensions/develop/migrate/checklist)  

### [Publishing guide](http://developer.chrome.com/docs/extensions/develop/migrate/publish-mv3)

Advice on publishing an updated extension.  
[Learn more](http://developer.chrome.com/docs/extensions/develop/migrate/publish-mv3)
