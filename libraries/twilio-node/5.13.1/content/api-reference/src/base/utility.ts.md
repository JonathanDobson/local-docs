---
title: "src/base/utility.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/base/utility.ts
---

# `src/base/utility.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/base/utility.ts

```ts
const INVALID_PATH_PARAM_CHARS = ["/", "?"];

export const trim = (str: string, c = "\\s") =>
  str.replace(new RegExp(`^([${c}]*)(.*?)([${c}]*)$`), "$2");

export function isValidPathParam(param: any): boolean {
  if (param === null || param === undefined) return false;

  const paramString = param.toString();

  return INVALID_PATH_PARAM_CHARS.every(
    (invalidChar) => !paramString.includes(invalidChar)
  );
}
```
