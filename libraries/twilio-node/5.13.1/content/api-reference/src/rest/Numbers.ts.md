---
title: "src/rest/Numbers.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Numbers.ts
---

# `src/rest/Numbers.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Numbers.ts

```ts
import { RegulatoryComplianceListInstance } from "./numbers/v2/regulatoryCompliance";
import NumbersBase from "./NumbersBase";

class Numbers extends NumbersBase {
  /**
   * @deprecated - Use v2.regulatoryCompliance instead
   */
  get regulatoryCompliance(): RegulatoryComplianceListInstance {
    console.warn(
      "regulatoryCompliance is deprecated. Use v2.regulatoryCompliance instead."
    );
    return this.v2.regulatoryCompliance;
  }
}

export = Numbers;
```
