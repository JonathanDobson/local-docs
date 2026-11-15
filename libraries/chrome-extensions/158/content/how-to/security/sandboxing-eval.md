---
title: "Use eval() in sandboxed iframes"
source: https://developer.chrome.com/docs/extensions/how-to/security/sandboxing-eval
---

# Use eval() in sandboxed iframes

Chrome's extension system enforces a fairly strict default [Content Security Policy (CSP)](https://developer.chrome.com/docs/extensions/reference/manifest/content-security-policy.md.txt#default_policy).
The policy restrictions are straightforward: script must be moved out-of-line into separate
JavaScript files, inline event handlers must be converted to use `addEventListener`, and `eval()` is
disabled.

We recognize, however, that a variety of libraries use `eval()` and `eval`-like constructs such as
`new Function()` for performance optimization and ease of expression. Templating libraries are
especially prone to this style of implementation. While some (like [Angular.js](https://angularjs.org/)) support CSP out
of the box, many popular frameworks haven't yet updated to a mechanism that is compatible with
extensions' `eval`-less world. Removing support for that functionality has therefore proven [more
problematic than expected](https://crbug.com/107538) for developers.

This document introduces sandboxing as a safe mechanism to include these libraries in your projects
without compromising on security.

## Why sandbox?

`eval` is dangerous inside an extension because the code it executes has access to everything in the
extension's high-permission environment. A slew of powerful `browser.*` APIs are available that could
severely impact a user's security and privacy; simple data exfiltration is the least of our worries.
The solution on offer is a sandbox in which `eval` can execute code without access either to the
extension's data or the extension's high-value APIs. No data, no APIs, no problem.

We accomplish this by listing specific HTML files inside the extension package as being sandboxed.
Whenever a sandboxed page is loaded, it will be moved to a [unique origin](https://www.whatwg.org/specs/web-apps/current-work/multipage/origin-0.html#sandboxed-origin-browsing-context-flag), and will be denied
access to `browser.*` APIs. If we load this sandboxed page into our extension via an `iframe`, we can
pass it messages, let it act upon those messages in some way, and wait for it to pass us back a
result. This simple messaging mechanism gives us everything we need to safely include `eval`-driven
code in our extension's workflow.

## Create and use a sandbox

If you'd like to dive straight into code, grab the [sandboxing sample extension and take
off](https://github.com/GoogleChrome/chrome-extensions-samples/tree/main/api-samples/sandbox/sandbox). It's a working example of a tiny messaging API built on top of the [Handlebars](https://handlebarsjs.com)
templating library, and it should give you everything you need to get going. For those of you who'd
like a little more explanation, let's walk through that sample together here.

### List files in manifest

Each file that ought to be run inside a sandbox must be listed in the extension manifest by adding a
`sandbox` property. This is a critical step, and it's easy to forget, so double check that
your sandboxed file is listed in the manifest. In this sample, we're sandboxing the file cleverly
named "sandbox.html". The manifest entry looks like this:

```json
{
  ...,
  "sandbox": {
     "pages": ["sandbox.html"]
  },
  ...
}
```

### Load the sandboxed file

In order to do something interesting with the sandboxed file, we need to load it in a context where
it can be addressed by the extension's code. Here, sandbox.html has been loaded into
an extension page using an `iframe`. The page's JavaScript file contains code that sends a message
into the sandbox whenever the browser action is clicked by finding the `iframe`
on the page, and calling `postMessage()` on its `contentWindow`. The message is an object
containing three properties: `context`, `templateName`, and `command`. We'll dive in to `context` and `command` in a moment.

service-worker.js:

```javascript
browser.action.onClicked.addListener(() => {
  browser.tabs.create({
    url: 'mainpage.html'
  });
  console.log('Opened a tab with a sandboxed page!');
});
```

extension-page.js:

```javascript
let counter = 0;
document.addEventListener('DOMContentLoaded', () => {
  document.getElementById('reset').addEventListener('click', function () {
    counter = 0;
    document.querySelector('#result').innerHTML = '';
  });

  document.getElementById('sendMessage').addEventListener('click', function () {
    counter++;
    let message = {
      command: 'render',
      templateName: 'sample-template-' + counter,
      context: { counter: counter }
    };
    document.getElementById('theFrame').contentWindow.postMessage(message, '*');
  });
```

> [!NOTE]
> **Note:** For general information about \<code\>postMessage()\</code\>, look at the \<a href="https://developer.mozilla.org/en/DOM/window.postMessage"\>\<code\>postMessage()\</code\> documentation on MDN \</a\>. It's quite complete and worth reading. In particular, note that data can only be passed back and forth if it's serializable. Functions, for instance, are not serializable.

### Do something dangerous

When `sandbox.html` is loaded, it loads the Handlebars library, and creates and compiles an inline
template in the way Handlebars suggests:

extension-page.html:

```html
<!DOCTYPE html>
<html>
  <head>
    <script src="mainpage.js"></script>
    <link href="styles/main.css" rel="stylesheet" />
  </head>
  <body>
    <div id="buttons">
      <button id="sendMessage">Click me</button>
      <button id="reset">Reset counter</button>
    </div>

    <div id="result"></div>

    <iframe id="theFrame" src="sandbox.html" style="display: none"></iframe>
  </body>
</html>
```

sandbox.html:

```html
   <script id="sample-template-1" type="text/x-handlebars-template">
      <div class='entry'>
        <h1>Hello</h1>
        <p>This is a Handlebar template compiled inside a hidden sandboxed
          iframe.</p>
        <p>The counter parameter from postMessage() (outer frame) is:
          </p>
      </div>
    </script>

    <script id="sample-template-2" type="text/x-handlebars-template">
      <div class='entry'>
        <h1>Welcome back</h1>
        <p>This is another Handlebar template compiled inside a hidden sandboxed
          iframe.</p>
        <p>The counter parameter from postMessage() (outer frame) is:
          </p>
      </div>
    </script>
```

This doesn't fail! Even though `Handlebars.compile` ends up using `new Function`, things work
exactly as expected, and we end up with a compiled template in `templates['hello']`.

### Pass the result back

We'll make this template available for use by setting up a message listener that accepts commands
from the extension page. We'll use the `command` passed in to determine what ought to be done (you could
imagine doing more than simply rendering; perhaps creating templates? Perhaps managing them in some
way?), and the `context` will be passed into the template directly for rendering. The rendered HTML
will be passed back to the extension page so the extension can do something useful with it later on:

```html
 <script>
      const templatesElements = document.querySelectorAll(
        "script[type='text/x-handlebars-template']"
      );
      let templates = {},
        source,
        name;

      // precompile all templates in this page
      for (let i = 0; i < templatesElements.length; i++) {
        source = templatesElements[i].innerHTML;
        name = templatesElements[i].id;
        templates[name] = Handlebars.compile(source);
      }

      // Set up message event handler:
      window.addEventListener('message', function (event) {
        const command = event.data.command;
        const template = templates[event.data.templateName];
        let result = 'invalid request';

       // if we don't know the templateName requested, return an error message
        if (template) {
          switch (command) {
            case 'render':
              result = template(event.data.context);
              break;
            // you could even do dynamic compilation, by accepting a command
            // to compile a new template instead of using static ones, for example:
            // case 'new':
            //   template = Handlebars.compile(event.data.templateSource);
            //   result = template(event.data.context);
            //   break;
              }
        } else {
            result = 'Unknown template: ' + event.data.templateName;
        }
        event.source.postMessage({ result: result }, event.origin);
      });
    </script>
```

Back in the extension page, we'll receive this message, and do something interesting with the `html`
data we've been passed. In this case, we'll just echo it out via a [notification](https://developer.chrome.com/docs/extensions/how-to/ui/notifications.md.txt), but
it's entirely possible to use this HTML safely as part of the extension's UI. Inserting it via
`innerHTML` doesn't pose a significant security risk as we trust the content which has been rendered
within the sandbox.

This mechanism makes templating straightforward, but it of course isn't limited to templating. Any
code that doesn't work out of the box under a strict Content Security Policy can be sandboxed; in
fact, it's often useful to sandbox components of your extensions that *would* run correctly in order
to restrict each piece of your program to the smallest set of privileges necessary for it to
properly execute. The [Writing Secure Web Apps and Chrome Extensions](https://www.youtube.com/watch?v=GBxv8SaX0gg) presentation from Google
I/O 2012 gives some good examples of these technique in action, and is worth 56 minutes of your
time.
