---
title: "src/base/Domain.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/base/Domain.ts
---

# `src/base/Domain.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/base/Domain.ts

```ts
import { Client as BaseTwilio, RequestOpts } from "./BaseTwilio";
import { trim } from "./utility";

/**
 * Base domain object
 */
export default class Domain {
  /**
   * Creates a Domain instance
   *
   * @param twilio - A Twilio Client
   * @param baseUrl - Base url for this domain
   */
  constructor(public twilio: BaseTwilio, public baseUrl: string) {}

  /**
   * Turn a uri into an absolute url
   *
   * @param uri - uri to transform
   * @returns absolute url
   */
  absoluteUrl(uri?: string): string {
    var result = "";
    if (typeof this.baseUrl === "string") {
      const cleanBaseUrl = trim(this.baseUrl, "/");
      result += cleanBaseUrl;
      result += "/";
    }
    if (typeof uri === "string") {
      uri = trim(uri, "/");
      if (result === "") {
        result += "/";
      }
      result += uri;
    }
    return result;
  }

  /**
   * Make request to this domain
   *
   * @param opts - request options
   * @returns request promise
   */
  request(opts: RequestOpts): Promise<any> {
    return this.twilio.request({
      ...opts,
      uri: this.absoluteUrl(opts.uri),
    });
  }
}
```
