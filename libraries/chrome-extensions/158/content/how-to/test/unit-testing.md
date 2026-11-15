---
title: "Unit testing Chrome Extensions"
source: https://developer.chrome.com/docs/extensions/how-to/test/unit-testing
---

# Unit testing Chrome Extensions

[Unit testing](https://wikipedia.org/wiki/Unit_testing) allows small sections of code to be tested in isolation from the rest
of your extension, and outside of the browser. For example, you could write a unit test to ensure
that a helper method correctly writes a value to storage.

Code written without using extension APIs can be tested as normal, using a framework such as
[Jest](https://jestjs.io/). To make code easier to test this way, consider using techniques such as
[dependency injection](https://wikipedia.org/wiki/Dependency_injection) which can help to remove dependencies on the chrome
namespace in your lower level implementation.

If you need to test code which includes extension APIs, consider using mocks.

## Example: Using mocks with Jest

Create a `jest.config.js` file, which declares a setup file that will run before all tests:

jest.config.js:

```javascript
module.exports = {
  setupFiles: ['<rootDir>/mock-extension-apis.js']
};
```

In `mock-extension-apis.js`, add implementations for the specific functions you expect to call:

mock-extension-apis.js:

```javascript
global.chrome = {
  tabs: {
    query: async () => { throw new Error("Unimplemented.") };
  }
};
```

Then, use `jest.spy` to mock a return value in a test:

```javascript
test("getActiveTabId returns active tab ID", async () => {
  jest.spyOn(browser.tabs, "query").mockResolvedValue([{
    id: 3,
    active: true,
    currentWindow: true
  }]);
  expect(await getActiveTabId()).toBe(3);
});
```

## Next steps

To ensure your extension functions as expected, we recommend adding [end-to-end tests](https://developer.chrome.com/docs/extensions/mv3/end-to-end-testing). See [Testing Chrome Extensions with Puppeteer](https://developer.chrome.com/docs/extensions/mv3/tut_puppeteer-testing) for a complete tutorial.
