---
title: "src/rest/Lookups.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Lookups.ts
---

# `src/rest/Lookups.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Lookups.ts

```ts
import { PhoneNumberListInstance } from "./lookups/v1/phoneNumber";
import LookupsBase from "./LookupsBase";

class Lookups extends LookupsBase {
  /**
   * @deprecated - Use v1.phoneNumbers instead
   */
  get phoneNumbers(): PhoneNumberListInstance {
    console.warn("phoneNumbers is deprecated. Use v1.phoneNumbers instead.");
    return this.v1.phoneNumbers;
  }
}

export = Lookups;
```
