---
title: "src/server/auth/handlers/metadata.ts"
source_url: https://github.com/modelcontextprotocol/typescript-sdk/blob/1.32.2/src/server/auth/handlers/metadata.ts
---

# `src/server/auth/handlers/metadata.ts` (modelcontextprotocol/typescript-sdk 1.32.2)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/1.32.2/src/server/auth/handlers/metadata.ts

```ts
import express, { RequestHandler } from 'express';
import { OAuthMetadata, OAuthProtectedResourceMetadata } from '../../../shared/auth.js';
import cors from 'cors';
import { allowedMethods } from '../middleware/allowedMethods.js';

export function metadataHandler(metadata: OAuthMetadata | OAuthProtectedResourceMetadata): RequestHandler {
    // Nested router so we can configure middleware and restrict HTTP method
    const router = express.Router();

    // Configure CORS to allow any origin, to make accessible to web-based MCP clients
    router.use(cors());

    router.use(allowedMethods(['GET', 'OPTIONS']));
    router.get('/', (req, res) => {
        res.status(200).json(metadata);
    });

    return router;
}
```
