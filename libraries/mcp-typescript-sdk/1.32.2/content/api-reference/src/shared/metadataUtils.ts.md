---
title: "src/shared/metadataUtils.ts"
source_url: https://github.com/modelcontextprotocol/typescript-sdk/blob/1.32.2/src/shared/metadataUtils.ts
---

# `src/shared/metadataUtils.ts` (modelcontextprotocol/typescript-sdk 1.32.2)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/1.32.2/src/shared/metadataUtils.ts

```ts
import { BaseMetadata } from '../types.js';

/**
 * Utilities for working with BaseMetadata objects.
 */

/**
 * Gets the display name for an object with BaseMetadata.
 * For tools, the precedence is: title → annotations.title → name
 * For other objects: title → name
 * This implements the spec requirement: "if no title is provided, name should be used for display purposes"
 */
export function getDisplayName(metadata: BaseMetadata | (BaseMetadata & { annotations?: { title?: string } })): string {
    // First check for title (not undefined and not empty string)
    if (metadata.title !== undefined && metadata.title !== '') {
        return metadata.title;
    }

    // Then check for annotations.title (only present in Tool objects)
    if ('annotations' in metadata && metadata.annotations?.title) {
        return metadata.annotations.title;
    }

    // Finally fall back to name
    return metadata.name;
}
```
