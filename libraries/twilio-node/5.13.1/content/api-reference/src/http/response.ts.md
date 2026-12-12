---
title: "src/http/response.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/http/response.ts
---

# `src/http/response.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/http/response.ts

```ts
export default class Response<TPayload> {
  constructor(
    public statusCode: number,
    public body: TPayload,
    public headers: any
  ) {}

  toString(): string {
    return "HTTP " + this.statusCode + " " + this.body;
  }
}
```
