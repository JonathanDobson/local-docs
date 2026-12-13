---
title: "src/rest/Serverless.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Serverless.ts
---

# `src/rest/Serverless.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Serverless.ts

```ts
import { ServiceListInstance } from "./serverless/v1/service";
import ServerlessBase from "./ServerlessBase";

class Serverless extends ServerlessBase {
  /**
   * @deprecated - Use v1.services instead
   */
  get services(): ServiceListInstance {
    console.warn("services is deprecated. Use v1.services instead.");
    return this.v1.services;
  }
}

export = Serverless;
```
