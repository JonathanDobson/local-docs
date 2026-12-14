---
title: "milvus/types/Response.ts"
source_url: https://github.com/milvus-io/milvus-sdk-node/blob/v2.6.17/milvus/types/Response.ts
---

# `milvus/types/Response.ts` (milvus-io/milvus-sdk-node v2.6.17)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/milvus-io/milvus-sdk-node/blob/v2.6.17/milvus/types/Response.ts

```ts
export interface GetVersionResponse {
  version: string;
}

export interface CheckHealthResponse {
  isHealthy: boolean;
  reasons: [];
}
```
