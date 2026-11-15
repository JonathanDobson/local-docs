---
title: "End-to-end testing for Chrome Extensions"
source: https://developer.chrome.com/docs/extensions/how-to/test/end-to-end-testing
---

# End-to-end testing for Chrome Extensions

End-to-end testing involves an extension package being built and loaded into a browser. A testing
tool communicates with the browser to automate interactions and test the same flows that a user
would go through. A library that supports end-to-end testing will generally provide ways of
controlling the browser, simulating user input and observing the current state of any open pages.

See [Testing Chrome Extensions with Puppeteer](https://developer.chrome.com/docs/extensions/mv3/tut_puppeteer-testing) for a tutorial and [Unit testing](https://developer.chrome.com/docs/extensions/mv3/unit-testing) for details on writing unit tests for Chrome extensions.

## Using browser testing libraries

Extensions are supported by a range of testing libraries.

| Library | Guidance |
|---|---|
| Puppeteer / Playwright | See Chrome Extensions ([Puppeteer](https://pptr.dev/guides/chrome-extensions) / [Playwright](https://playwright.dev/docs/chrome-extensions)). |
| Selenium | Use the [ChromeOptions](https://www.selenium.dev/documentation/webdriver/browsers/chrome/) object to load extensions. More information is available [here](https://chromedriver.chromium.org/extensions). |
| WebDriverIO | See [Web Extension Testing](https://webdriver.io/docs/extension-testing/web-extensions/). |

## Running tests in headless Chrome

When running tests as part of an automated workflow, it is often necessary to load your extension on
a machine that does not have a screen. Chrome's [new headless](https://developer.chrome.com/articles/new-headless) mode allows Chrome to
be run in an unattended environment like this. Start Chrome using the `--headless=new` flag
(headless currently defaults to "old", which does not support loading extensions). Depending on the
automation tool you choose, there may be a setting that adds the flag for you automatically.

## Setting an extension ID

It is often desirable to have a fixed extension ID in tests. This makes many common tasks easier such as allow-listing the extension's origin on a server it needs to communicate with, or opening extension pages within tests. To do this, follow the steps under [Keeping a consistent extension ID](https://developer.chrome.com/docs/extensions/mv3/manifest/key#keep-consistent-id).

## Testing extension pages

Extension pages can be accessed using their corresponding URL, e.g `chrome-extension://<id>/index.html`. Use the normal navigation methods available in your automation tool of choice to navigate to these URLs.

## Testing an extension popup

With some libraries, you may be able to open the popup using the [`action.openPopup()`](https://developer.chrome.com/docs/extensions/reference/api/action.md.txt#method-openPopup) API and then get a reference to the new context. Puppeteer, for example, documents how to do this in their [Chrome Extensions guide](https://pptr.dev/guides/chrome-extensions).

If this is not possible in your library of choice, open the popup's URL in a new tab. If your popup uses the active tab, consider implementing an override where a tab ID can be passed explicitly to your popup. For example:

```javascript
const URL_PARAMS = new URLSearchParams(window.location.search);

async function getActiveTab() {
  // Open popup.html?tab=5 to use tab ID 5, etc.
  if (URL_PARAMS.has("tab")) {
    return await browser.tabs.get(parseInt(URL_PARAMS.get("tab")));
  }

  const tabs = await browser.tabs.query({
    active: true,
    currentWindow: true
  });

  return tabs[0];
}
```

## Inspecting extension state

To avoid test failures when you change the internal behavior of your extension, it is generally best
practice to avoid accessing internal state in an integration test. Instead, you should base your
tests on what is visible to the user. However, it can sometimes be desirable to directly access data
from the extension. In these cases, consider executing code in the context of an extension page.

In Puppeteer:

```javascript
const workerTarget = await browser.waitForTarget(
  target => target.type() === 'service_worker'
);
const worker = await workerTarget.worker();

const value = await worker.evaluate(() => {
  browser.storage.local.get('foo');
});
```

In Selenium:

```javascript
// Selenium doesn't allow us to access the service worker, so we need to open an extension page where we can execute the code
await driver.get('chrome-extension://<id>/popup.html');
await driver.executeAsyncScript(
  'const callback = arguments[arguments.length - 1];' +
  'browser.storage.local.get(\'foo\').then(callback);'
);
```

## Testing service worker termination

To learn about testing service worker termination, see
[testing service worker termination with Puppeteer](https://developer.chrome.com/docs/extensions/how-to/test/test-serviceworker-termination-with-puppeteer.md.txt). We also
have a [sample](https://github.com/GoogleChrome/chrome-extensions-samples/tree/main/functional-samples/tutorial.terminate-sw) for Puppeteer and Selenium.

Note that when using some testing frameworks, service workers may not terminate
automatically as they would in normal usage. This is the case in Selenium. It
relies on ChromeDriver which attaches a debugger to all service workers
preventing them from being stopped.
