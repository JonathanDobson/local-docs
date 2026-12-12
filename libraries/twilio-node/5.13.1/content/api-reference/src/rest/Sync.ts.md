---
title: "src/rest/Sync.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Sync.ts
---

# `src/rest/Sync.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Sync.ts

```ts
import { ServiceListInstance } from "./sync/v1/service";
import SyncBase from "./SyncBase";

class Sync extends SyncBase {
  /**
   * @deprecated - Use v1.services instead
   */
  get services(): ServiceListInstance {
    console.warn("services is deprecated. Use v1.services instead.");
    return this.v1.services;
  }
}

export = Sync;
```
