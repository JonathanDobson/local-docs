---
title: "src/rest/IpMessaging.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/IpMessaging.ts
---

# `src/rest/IpMessaging.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/IpMessaging.ts

```ts
import { CredentialListInstance } from "./ipMessaging/v2/credential";
import { ServiceListInstance } from "./ipMessaging/v2/service";
import IpMessagingBase from "./IpMessagingBase";

class IpMessaging extends IpMessagingBase {
  /**
   * @deprecated - Use v2.credentials instead
   */
  get credentials(): CredentialListInstance {
    console.warn("credentials is deprecated. Use v2.credentials instead.");
    return this.v2.credentials;
  }

  /**
   * @deprecated - Use v2.services instead
   */
  get services(): ServiceListInstance {
    console.warn("services is deprecated. Use v2.services instead.");
    return this.v2.services;
  }
}

export = IpMessaging;
```
