---
title: "src/credential_provider/NoAuthCredentialProvider.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/credential_provider/NoAuthCredentialProvider.ts
---

# `src/credential_provider/NoAuthCredentialProvider.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/credential_provider/NoAuthCredentialProvider.ts

```ts
import CredentialProvider from "./CredentialProvider";
import AuthStrategy from "../auth_strategy/AuthStrategy";
import NoAuthStrategy from "../auth_strategy/NoAuthStrategy";

namespace NoAuthCredentialProvider {
  export class NoAuthCredentialProvider extends CredentialProvider {
    constructor() {
      super("noauth");
    }

    public toAuthStrategy(): AuthStrategy {
      return new NoAuthStrategy();
    }
  }
}

export = NoAuthCredentialProvider;
```
