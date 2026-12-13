---
title: "src/http/bearer_token/TokenManager.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/http/bearer_token/TokenManager.ts
---

# `src/http/bearer_token/TokenManager.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/http/bearer_token/TokenManager.ts

```ts
export default abstract class TokenManager {
  abstract fetchToken(): Promise<string>;
}
```
