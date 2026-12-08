---
title: "src/rest/Bulkexports.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Bulkexports.ts
---

# `src/rest/Bulkexports.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Bulkexports.ts

```ts
import { ExportListInstance } from "./bulkexports/v1/export";
import { ExportConfigurationListInstance } from "./bulkexports/v1/exportConfiguration";
import BulkexportsBase from "./BulkexportsBase";

class Bulkexports extends BulkexportsBase {
  /**
   * @deprecated - Use v1.exports instead
   */
  get exports(): ExportListInstance {
    console.warn("exports is deprecated. Use v1.exports instead.");
    return this.v1.exports;
  }

  /**
   * @deprecated - Use v1.exportConfiguration instead
   */
  get exportConfiguration(): ExportConfigurationListInstance {
    console.warn(
      "exportConfiguration is deprecated. Use v1.exportConfiguration instead."
    );
    return this.v1.exportConfiguration;
  }
}

export = Bulkexports;
```
