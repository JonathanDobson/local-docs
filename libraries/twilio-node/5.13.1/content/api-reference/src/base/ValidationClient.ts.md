---
title: "src/base/ValidationClient.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/base/ValidationClient.ts
---

# `src/base/ValidationClient.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/base/ValidationClient.ts

```ts
namespace ValidationClient {
  export interface ValidationClientOptions {
    accountSid: string;
    credentialSid: string;
    signingKey: string;
    privateKey: string;
    algorithm?: string;
  }
}

export = ValidationClient;
```
