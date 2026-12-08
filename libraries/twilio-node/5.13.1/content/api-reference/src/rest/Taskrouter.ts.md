---
title: "src/rest/Taskrouter.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Taskrouter.ts
---

# `src/rest/Taskrouter.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/Taskrouter.ts

```ts
import { WorkspaceListInstance } from "./taskrouter/v1/workspace";
import TaskrouterBase from "./TaskrouterBase";

class Taskrouter extends TaskrouterBase {
  /**
   * @deprecated - Use v1.workspaces instead
   */
  get workspaces(): WorkspaceListInstance {
    console.warn("workspaces is deprecated. Use v1.workspaces instead.");
    return this.v1.workspaces;
  }
}

export = Taskrouter;
```
