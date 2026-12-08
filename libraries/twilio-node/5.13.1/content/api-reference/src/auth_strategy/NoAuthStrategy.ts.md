---
title: "src/auth_strategy/NoAuthStrategy.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/auth_strategy/NoAuthStrategy.ts
---

# `src/auth_strategy/NoAuthStrategy.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/auth_strategy/NoAuthStrategy.ts

```ts
import AuthStrategy from "./AuthStrategy";

export default class NoAuthStrategy extends AuthStrategy {
  constructor() {
    super("noauth");
  }

  getAuthString(): Promise<string> {
    return Promise.resolve("");
  }

  requiresAuthentication(): boolean {
    return false;
  }
}
```
