---
title: "src/rest/Studio.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Studio.ts
---

# `src/rest/Studio.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Studio.ts

```ts
import { FlowListInstance } from "./studio/v2/flow";
import { FlowValidateListInstance } from "./studio/v2/flowValidate";
import StudioBase from "./StudioBase";

class Studio extends StudioBase {
  /**
   * @deprecated - Use v2.flows instead
   */
  get flows(): FlowListInstance {
    console.warn("flows is deprecated. Use v2.flows instead.");
    return this.v2.flows;
  }

  /**
   * @deprecated - Use v2.flowValidate instead
   */
  get flowValidate(): FlowValidateListInstance {
    console.warn("flowValidate is deprecated. Use v2.flowValidate instead.");
    return this.v2.flowValidate;
  }
}

export = Studio;
```
