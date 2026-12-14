---
title: "milvus/bulkwriter/LocalStorage.ts"
source_url: https://github.com/milvus-io/milvus-sdk-node/blob/v2.6.17/milvus/bulkwriter/LocalStorage.ts
---

# `milvus/bulkwriter/LocalStorage.ts` (milvus-io/milvus-sdk-node v2.6.17)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/milvus-io/milvus-sdk-node/blob/v2.6.17/milvus/bulkwriter/LocalStorage.ts

```ts
import { Storage } from './Types';

export class LocalStorage implements Storage {
  async write(localPath: string, _remotePath: string): Promise<string> {
    return localPath;
  }
}
```
