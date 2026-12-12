---
title: "src/rest/Proxy.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Proxy.ts
---

# `src/rest/Proxy.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Proxy.ts

```ts
import { ServiceListInstance } from "./proxy/v1/service";
import ProxyBase from "./ProxyBase";

class Proxy extends ProxyBase {
  /**
   * @deprecated - Use v1.services instead
   */
  get services(): ServiceListInstance {
    console.warn("services is deprecated. Use v1.services instead.");
    return this.v1.services;
  }
}

export = Proxy;
```
