---
title: "src/rest/Chat.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Chat.ts
---

# `src/rest/Chat.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Chat.ts

```ts
import { CredentialListInstance } from "./chat/v2/credential";
import { ServiceListInstance } from "./chat/v2/service";
import { ChannelListInstance } from "./chat/v3/channel";
import ChatBase from "./ChatBase";

class Chat extends ChatBase {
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

  /**
   * @deprecated - Use v3.channels instead
   */
  get channels(): ChannelListInstance {
    console.warn("channels is deprecated. Use v3.channels instead.");
    return this.v3.channels;
  }
}

export = Chat;
```
