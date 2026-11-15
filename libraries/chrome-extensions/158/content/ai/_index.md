---
title: "Extensions and AI"
source: https://developer.chrome.com/docs/extensions/ai
---

# Extensions and AI

![](http://developer.chrome.com/static/docs/extensions/ai/images/built-in.png)

### Extensions and AI

AI can mean many things: machine learning, large language models, generative AI, and more. Find resources built to help you understand how to effectively use AI in Chrome Extensions. ![](http://developer.chrome.com/static/docs/extensions/ai/images/prompt.png)

### Build extensions with AI coding tools

Learn how to work with AI coding tools to build and debug your extensions and unlock faster, smarter development and more powerful user experiences.

**Install Chrome extensions skill from Modern Web Guidance via CLI:**

```bash
npx skills add GoogleChrome/modern-web-guidance --skill chrome-extensions
```
[Get started](http://developer.chrome.com/docs/extensions/ai/build-with-ai.md.txt)

### Enhance browsing with AI-powered extensions

With Extensions, you can control web content and customize the browser, improving user experience on the web. Take this to the next level with AI.

-

  #### Control web content

  Use AI to help create and comprehend content on the web.
-

  #### Make the browser more helpful

  Use extension APIs to enrich the bookmark experience, provide a better new tab page or make it easier to re-discover content from your browsing history.
-

  #### Customize the browser

  Seamlessly embed AI functionality into the browser with a side panel, new-tab page, action bar, or context menus.
[Video](https://www.youtube.com/watch?v=8iIvAMZ-XYU)

### Build AI-powered Chrome Extensions with Gemini

Learn how to use client-side, on-device, and cloud-hosted AI to optimize the web and browser for your needs and the needs of your users. With Gemini's powerful multimodal APIs, you can build completely new experiences. Watch as we examine use cases and endless possibilities of AI in Chrome Extensions. [Video](https://www.youtube.com/watch?v=FBFcNPa36m8)

### [Even more use cases](https://developers.googleblog.com/how-its-made-exploring-ai-x-learning-through-shiffbot-an-ai-experiment-powered-by-the-gemini-api/)

You can build AI-powered extensions that summarize text, help with translation, generate content, assist with coding, provide recommendations, personalize user interfaces, and so much more. Check out how the Google Creative Lab team used AI and extensions to build an interactive creative coding experience. [Read more](https://developers.googleblog.com/how-its-made-exploring-ai-x-learning-through-shiffbot-an-ai-experiment-powered-by-the-gemini-api/)

## Integrate AI with extensions

### Client-side AI

Client-side AI is the latest offering for bringing powerful models to users, while protecting sensitive data and improving latency. Client-side AI cannot completely replace and replicate the work you do on the cloud, however, client-side AI can unlock great possibilities for your extensions such as ability to use purpose-built models, faster response times, offline availability and more.

- [Learn more about client-side AI](http://developer.chrome.com/docs/ai/client-side.md.txt)

### Cloud AI

Cloud AI offers a blend of power, scaleability and ease of integration. Cloud platforms provide access to cutting-edge hardware and software, ensuring high performance and continuous improvement through regular updates. The Gemini ecosystem brings together all of Google's models, products and platforms.

- [Learn more about Gemini](https://ai.google/gemini-ecosystem)

## Agentic AI and extensions

### WebMCP

WebMCP is a proposed web standard to build and expose structured tools for AI agents. This can significantly improve the performance and reliability of agent actuation.

- [Read the docs](http://developer.chrome.com/docs/ai/webmcp.md.txt) [WebMCP tool security](http://developer.chrome.com/docs/ai/webmcp/secure-tools.md.txt)

### Security considerations

Agent developers must build responsible and secure agents. We identify some security techniques relevant to agents using WebMCP.

- [Read our guidance](http://developer.chrome.com/docs/agents/security.md.txt)

## Built-in AI APIs

Try the new built-in AI APIs in Chrome extensions. [![](http://developer.chrome.com/static/docs/ai/prompt-api/images/cover.png)](http://developer.chrome.com/docs/ai/prompt-api.md.txt)

### [Prompt API](http://developer.chrome.com/docs/ai/prompt-api.md.txt)

Discover the infinite possibilities of the Prompt API. [![](http://developer.chrome.com/static/docs/ai/writer-api/image/cover.png)](http://developer.chrome.com/docs/ai/writer-api.md.txt) Sign up for the origin trial

### [Writer API](http://developer.chrome.com/docs/ai/writer-api.md.txt)

Create new content that conforms to a specified writing task. [![](http://developer.chrome.com/static/docs/ai/rewriter-api/image/cover.png)](http://developer.chrome.com/docs/ai/rewriter-api.md.txt) Sign up for the origin trial

### [Rewriter API](http://developer.chrome.com/docs/ai/rewriter-api.md.txt)

Help your users refine existing text. Make it longer or shorter or change the tone. [![](http://developer.chrome.com/static/docs/ai/translator-api/images/cover.png)](http://developer.chrome.com/docs/ai/translator-api.md.txt)

### [Translator API](http://developer.chrome.com/docs/ai/translator-api.md.txt)

Live translate text in the browser and help users contribute in their first language. [![](http://developer.chrome.com/static/docs/ai/language-detection/images/cover.png)](http://developer.chrome.com/docs/ai/language-detection.md.txt)

### [Language Detector API](http://developer.chrome.com/docs/ai/language-detection.md.txt)

Identify the language used in any given text with the Language Detector API. [![](http://developer.chrome.com/static/docs/ai/summarizer-api/images/cover.png)](http://developer.chrome.com/docs/ai/summarizer-api.md.txt)

### [Summarizer API](http://developer.chrome.com/docs/ai/summarizer-api.md.txt)

Generate different types of summaries in varied lengths and formats. [![](http://developer.chrome.com/static/docs/ai/proofreader-api/image/cover.png)](http://developer.chrome.com/docs/ai/proofreader-api.md.txt)

### [Proofreader API](http://developer.chrome.com/docs/ai/proofreader-api.md.txt)

Improve your content readability and grammar.

## AI-powered extensions in action

Check out the examples that demonstrate what's possible with Gemini in Chrome extensions. [![](http://developer.chrome.com/static/docs/extensions/ai/images/cloud-sample-bg.png)](https://github.com/GoogleChrome/chrome-extensions-samples/tree/main/functional-samples/ai.gemini-in-the-cloud)

### [How to use the Gemini Cloud API in a Chrome extension](https://github.com/GoogleChrome/chrome-extensions-samples/tree/main/functional-samples/ai.gemini-in-the-cloud)

Try out an extension that provides a chat interface for the Gemini API. Explore the code demonstrates how to use the Gemini Cloud API in a Chrome extension. [![](http://developer.chrome.com/static/docs/extensions/ai/images/built-in-sample.png)](https://github.com/GoogleChrome/chrome-extensions-samples/tree/main/functional-samples/ai.gemini-on-device)

### [How to use the Prompt API in a Chrome extension](https://github.com/GoogleChrome/chrome-extensions-samples/tree/main/functional-samples/ai.gemini-on-device)

This extension provides a chat interface using the Prompt API with Gemini Nano in Chrome. Try out the extension and explore the code. [![](http://developer.chrome.com/static/docs/extensions/ai/images/summarization-sample.png)](https://github.com/GoogleChrome/chrome-extensions-samples/tree/main/functional-samples/ai.gemini-on-device-summarization)

### [Client-side summarization with an on-device model](https://github.com/GoogleChrome/chrome-extensions-samples/tree/main/functional-samples/ai.gemini-on-device-summarization)

Try out an extension that summarizes the content of the currently open tab, built with the Summarizer API in Chrome.

## Origin trials and Early Preview Program

Join the origin trials and start using AI APIs in production. [How to join an origin trial](http://developer.chrome.com/docs/extensions/how-to/web-platform/origin-trials.md.txt) [![](http://developer.chrome.com/static/blog/ai-api-updates-io25/image/cover.png)](http://developer.chrome.com/blog/ai-api-updates-io25.md.txt)

### [New APIs at I﻿/﻿O 2025](http://developer.chrome.com/blog/ai-api-updates-io25.md.txt)

At Google I﻿/﻿O 2025, we announced APIs that have begun origin trials and a brand new API for Early Preview Program participants. [Read the blog](http://developer.chrome.com/blog/ai-api-updates-io25.md.txt) [![](http://developer.chrome.com/static/blog/improved-summaries-gemini-nano/image/hero.png)](http://developer.chrome.com/blog/improved-summaries-gemini-nano.md.txt)

### [Higher quality summaries with LoRA](http://developer.chrome.com/blog/improved-summaries-gemini-nano.md.txt)

Chrome collaborated with Google Cloud to fine-tune Gemini Nano with low-rank adaptation (LoRA), to enhance the experience and output quality for all summary styles and lengths. [Read the blog](http://developer.chrome.com/blog/improved-summaries-gemini-nano.md.txt) [![](http://developer.chrome.com/static/docs/extensions/ai/images/preview-form.png)](http://developer.chrome.com/docs/ai/join-epp.md.txt)

### [Participate in the built-in AI Early Preview Program](http://developer.chrome.com/docs/ai/join-epp.md.txt)

Join the EPP to provide feedback on early-stage ideas and test in-progress APIs. Your input helps shape the APIs, to ensure they meet your needs, and informs discussions with browser vendors. [Join the EPP](http://developer.chrome.com/docs/ai/join-epp.md.txt) [Learn more](http://developer.chrome.com/docs/ai/built-in)

## Best practices

Follow this guidance to make sure your extensions are safe, secure, and efficient.

### When possible, use smaller models

For larger, client-side models, trigger the download after the extension is installed. Manage the life cycle of your model independently of your extension and your users won't have to download the model with every extension update. Note that models are not considered remote hosted code.

### Protect your API keys

Never share your keys with Chrome Web Store. Ask users to provide an API key. Proxy calls through your own server. Fetch the API key from your server before using it.

### Protect user privacy

If you're using AI in the cloud or otherwise sharing user input with a server, update your privacy policy to include what information is shared. [web.dev](https://web.dev/explore/ai)

### [What is AI?](https://web.dev/articles/ai-overview)

Understand the basics and definitions of the various emerging technologies, often referred to as AI. [Read the docs](https://web.dev/articles/ai-overview) [developer.chrome.com](http://developer.chrome.com/docs/extensions/develop)

### [Learn how to build extensions](http://developer.chrome.com/docs/extensions/develop)

Learn how extensions work, what they can do, and how to build them. [Read the docs](http://developer.chrome.com/docs/extensions/develop) [developer.chrome.com](http://developer.chrome.com/docs/ai)

### [AI on Chrome](http://developer.chrome.com/docs/ai)

Discover how AI can make it easier for developers to build powerful experiences on the web. [Read the docs](http://developer.chrome.com/docs/ai)
