---
title: "src/credential_provider/CredentialProvider.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/credential_provider/CredentialProvider.ts
---

# `src/credential_provider/CredentialProvider.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/credential_provider/CredentialProvider.ts

```ts
import AuthStrategy from "../auth_strategy/AuthStrategy";

export default abstract class CredentialProvider {
  private authType: string;
  protected constructor(authType: string) {
    this.authType = authType;
  }
  getAuthType(): string {
    return this.authType;
  }
  abstract toAuthStrategy(): AuthStrategy;
}
```
