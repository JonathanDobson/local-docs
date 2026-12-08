---
title: "src/rest/Trunking.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Trunking.ts
---

# `src/rest/Trunking.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Trunking.ts

```ts
import { TrunkListInstance } from "./trunking/v1/trunk";
import TrunkingBase from "./TrunkingBase";

class Trunking extends TrunkingBase {
  /**
   * @deprecated - Use v1.trunks instead
   */
  get trunks(): TrunkListInstance {
    console.warn("trunks is deprecated. Use v1.trunks instead.");
    return this.v1.trunks;
  }
}

export = Trunking;
```
