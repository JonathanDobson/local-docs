---
title: "src/rest/FrontlineApi.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/FrontlineApi.ts
---

# `src/rest/FrontlineApi.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/FrontlineApi.ts

```ts
import { UserListInstance } from "./frontlineApi/v1/user";
import FrontlineApiBase from "./FrontlineApiBase";

class FrontlineApi extends FrontlineApiBase {
  /**
   * @deprecated - Use v1.users instead
   */
  get users(): UserListInstance {
    console.warn("users is deprecated. Use v1.users instead.");
    return this.v1.users;
  }
}

export = FrontlineApi;
```
