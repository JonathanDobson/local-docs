---
title: "milvus/utils/logger.ts"
source_url: https://github.com/milvus-io/milvus-sdk-node/blob/v2.6.17/milvus/utils/logger.ts
---

# `milvus/utils/logger.ts` (milvus-io/milvus-sdk-node v2.6.17)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/milvus-io/milvus-sdk-node/blob/v2.6.17/milvus/utils/logger.ts

```ts
import { createLogger, transports, format } from 'winston';

const level =
  process.env.NODE_ENV === 'test' || process.env.NODE_ENV === 'debug'
    ? 'debug'
    : 'info';

export const logger = createLogger({
  transports: [new transports.Console()],
  format: format.combine(
    format.colorize(),
    format.timestamp(),
    format.printf(({ timestamp, level, message, service }) => {
      return `[${timestamp}] ${service} ${level}: ${message}`;
    })
  ),
  defaultMeta: {
    service: 'Milvus-sdk-node',
  },
  level,
});
```
