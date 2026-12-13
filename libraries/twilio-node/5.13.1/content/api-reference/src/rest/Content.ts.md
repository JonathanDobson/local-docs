---
title: "src/rest/Content.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Content.ts
---

# `src/rest/Content.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Content.ts

```ts
import ContentBase from "./ContentBase";
import { ContentListInstance } from "./content/v1/content";

class Content extends ContentBase {
  /**
   * @deprecated - Use v1.contents instead
   */
  get contents(): ContentListInstance {
    console.warn("contents is deprecated. Use v1.contents instead.");
    return this.v1.contents;
  }
}

export = Content;
```
