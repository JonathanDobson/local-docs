---
title: "src/auth_strategy/BasicAuthStrategy.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/auth_strategy/BasicAuthStrategy.ts
---

# `src/auth_strategy/BasicAuthStrategy.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/auth_strategy/BasicAuthStrategy.ts

```ts
import AuthStrategy from "./AuthStrategy";

export default class BasicAuthStrategy extends AuthStrategy {
  private username: string;
  private password: string;

  constructor(username: string, password: string) {
    super("basic");
    this.username = username;
    this.password = password;
  }

  getAuthString(): Promise<string> {
    const auth = Buffer.from(this.username + ":" + this.password).toString(
      "base64"
    );
    return Promise.resolve(`Basic ${auth}`);
  }

  requiresAuthentication(): boolean {
    return true;
  }
}
```
