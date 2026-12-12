---
title: "src/rest/PreviewIam.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/PreviewIam.ts
---

# `src/rest/PreviewIam.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/rest/PreviewIam.ts

```ts
import { TokenListInstance } from "./previewIam/v1/token";
import { AuthorizeListInstance } from "./previewIam/v1/authorize";
import PreviewIamBase from "./PreviewIamBase";
import { OrganizationListInstance } from "./previewIam/versionless/organization";
import Versionless from "./previewIam/Versionless";

class PreviewIam extends PreviewIamBase {
  _organization?: OrganizationListInstance;
  /**
   * @deprecated - Use v1.tokens instead
   */
  get tokens(): TokenListInstance {
    console.warn("tokens is deprecated. Use v1.tokens instead.");
    return this.v1.token;
  }

  /**
   * @deprecated - Use v1.authorize instead
   */
  get authorize(): AuthorizeListInstance {
    console.warn("authorize is deprecated. Use v1.authorize instead.");
    return this.v1.authorize;
  }

  /** Getter for organization resource */
  get organization(): OrganizationListInstance {
    this._organization =
      this._organization || new Versionless(this).organization;
    return this._organization;
  }
}

export = PreviewIam;
```
