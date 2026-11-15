---
title: "File an extension bug"
source: https://developer.chrome.com/docs/extensions/support/file-a-bug
---

# File an extension bug

> [!NOTE]
> **Note:** If you need to report a documentation error, go straight to our [reporting site.](https://issuetracker.google.com/issues/new?component=1400036&template=1897236)

While developing an extension, you may find behavior that does not match the extension's documentation or is otherwise unexpected. This may be the result of a Chrome bug or something we should add to the documentation. Regardless, let us know by filing an appropriate issue report. Provide enough information to reproduce the issue by following these steps:

1. Before filing a bug, [search the Chromium issue tracker](https://developer.chrome.com/docs/extensions/support/find-a-bug.md.txt) to verify that your issue hasn't already been reported.
2. Build a *minimal* test extension to demonstrate the issue to us. It should have as little code as possible---generally 100 lines or fewer---to demonstrate the bug. If you can't reproduce the bug in this space, it may indicate it is in your own code. Consider searching for a solution or posting a question in the [Chrome Extensions Mailing List](https://groups.google.com/a/chromium.org/group/chromium-extensions/topics).
3. File an issue in [the issue tracker](https://issuetracker.google.com/u/1/issues/new?component=1456110). Be as explicit as possible when filling out the bug. The easier it is to reproduce the issue, the greater the chance it will be fixed promptly.
   - Choose a descriptive title.
   - Specify the Chrome version and platform where you see the behavior.
   - Explain the steps needed to reproduce the bug.
   - Describe the expected and actual behavior.
   - Add a link to your test extension.
   - Add screenshots, if appropriate.
   - If your bug relates to service worker lifetime behavior, include the section of the `chrome://extensions-internals` page relating to your extension.
   - If your bug relates to a crash, upload it at `chrome://crashes` and share the crash ID.
4. Wait for the bug to be updated. Most extension bugs are triaged within a week, although it can sometimes take longer. *Do not reply to the bug requesting an update* . If your bug has not been modified after two weeks, post a message to the [Chrome Extensions Mailing List](https://groups.google.com/a/chromium.org/group/chromium-extensions/topics) with a link to your bug.
5. If you originally reported your bug in the discussion group and were directed here, post a link to the issue you created or found in the discussion group thread. This makes it easier for others who encounter the same issue.
