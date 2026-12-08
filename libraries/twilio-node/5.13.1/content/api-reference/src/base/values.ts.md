---
title: "src/base/values.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/base/values.ts
---

# `src/base/values.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/base/values.ts

```ts
/**
 * @namespace values
 */

/**
 * Removes all undefined values of an object
 *
 * @param obj - object to filter
 * @returns object with no undefined values
 */
export function of(obj: Object): Object {
  return Object.fromEntries(
    Object.entries(obj).filter((entry) => entry[1] !== undefined)
  );
}
```
