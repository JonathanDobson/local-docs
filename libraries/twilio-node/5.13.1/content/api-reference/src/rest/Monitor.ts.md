---
title: "src/rest/Monitor.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Monitor.ts
---

# `src/rest/Monitor.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Monitor.ts

```ts
import { AlertListInstance } from "./monitor/v1/alert";
import { EventListInstance } from "./monitor/v1/event";
import MonitorBase from "./MonitorBase";

class Monitor extends MonitorBase {
  /**
   * @deprecated - Use v1.alerts instead
   */
  get alerts(): AlertListInstance {
    console.warn("alerts is deprecated. Use v1.alerts instead.");
    return this.v1.alerts;
  }

  /**
   * @deprecated - Use v1.events instead
   */
  get events(): EventListInstance {
    console.warn("events is deprecated. Use v1.events instead.");
    return this.v1.events;
  }
}

export = Monitor;
```
