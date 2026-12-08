---
title: "src/auth_strategy/AuthStrategy.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/auth_strategy/AuthStrategy.ts
---

# `src/auth_strategy/AuthStrategy.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/auth_strategy/AuthStrategy.ts

```ts
export default abstract class AuthStrategy {
  private authType: string;
  protected constructor(authType: string) {
    this.authType = authType;
  }
  getAuthType(): string {
    return this.authType;
  }
  abstract getAuthString(): Promise<string>;
  abstract requiresAuthentication(): boolean;
}
```
