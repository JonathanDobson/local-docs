---
title: "src/rest/Events.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Events.ts
---

# `src/rest/Events.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Events.ts

```ts
import { EventTypeListInstance } from "./events/v1/eventType";
import { SchemaListInstance } from "./events/v1/schema";
import { SinkListInstance } from "./events/v1/sink";
import { SubscriptionListInstance } from "./events/v1/subscription";
import EventsBase from "./EventsBase";

class Events extends EventsBase {
  /**
   * @deprecated - Use v1.eventTypes instead
   */
  get eventTypes(): EventTypeListInstance {
    console.warn("eventTypes is deprecated. Use v1.eventTypes instead.");
    return this.v1.eventTypes;
  }

  /**
   * @deprecated - Use v1.schemas instead
   */
  get schemas(): SchemaListInstance {
    console.warn("schemas is deprecated. Use v1.schemas instead.");
    return this.v1.schemas;
  }

  /**
   * @deprecated - Use v1.sinks instead
   */
  get sinks(): SinkListInstance {
    console.warn("sinks is deprecated. Use v1.sinks instead.");
    return this.v1.sinks;
  }

  /**
   * @deprecated - Use v1.subscriptions instead
   */
  get subscriptions(): SubscriptionListInstance {
    console.warn("subscriptions is deprecated. Use v1.subscriptions instead.");
    return this.v1.subscriptions;
  }
}

export = Events;
```
