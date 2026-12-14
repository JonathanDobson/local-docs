---
title: "milvus/types/GlobalCluster.ts"
source_url: https://github.com/milvus-io/milvus-sdk-node/blob/v2.6.17/milvus/types/GlobalCluster.ts
---

# `milvus/types/GlobalCluster.ts` (milvus-io/milvus-sdk-node v2.6.17)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/milvus-io/milvus-sdk-node/blob/v2.6.17/milvus/types/GlobalCluster.ts

```ts
/**
 * Bitset flags for cluster capabilities.
 */
export const ClusterCapability = {
  READABLE: 0b01, // bit 0
  WRITABLE: 0b10, // bit 1
  PRIMARY: 0b11, // read + write
} as const;

/**
 * Information about a cluster in the global topology.
 */
export interface ClusterInfo {
  clusterId: string;
  endpoint: string;
  capability: number;
}

/**
 * Global cluster topology containing all clusters.
 */
export interface GlobalTopology {
  version: number;
  clusters: ClusterInfo[];
}
```
