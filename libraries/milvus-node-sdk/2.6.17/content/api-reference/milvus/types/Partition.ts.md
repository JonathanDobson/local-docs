---
title: "milvus/types/Partition.ts"
source_url: https://github.com/milvus-io/milvus-sdk-node/blob/v2.6.17/milvus/types/Partition.ts
---

# `milvus/types/Partition.ts` (milvus-io/milvus-sdk-node v2.6.17)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/milvus-io/milvus-sdk-node/blob/v2.6.17/milvus/types/Partition.ts

```ts
import { ResStatus, TimeStampArray, collectionNameReq } from './Common';
import { CollectionData } from './';
import { ShowPartitionsType } from '../';

interface PartitionParent extends collectionNameReq {
  partition_name: string;
}
export interface CreatePartitionReq extends PartitionParent {}
export interface HasPartitionReq extends PartitionParent {}
export interface DropPartitionReq extends PartitionParent {}
export interface GetPartitionStatisticsReq extends PartitionParent {}
export interface ShowPartitionsReq extends collectionNameReq {
  type?: ShowPartitionsType; // optional, partition type
}

export interface LoadPartitionsReq extends collectionNameReq {
  partition_names: string[]; // required, partition names
  replica_number?: number; // optional, replica number, default is 1
  resource_groups?: string[]; // optional, resource groups
}

export interface ReleasePartitionsReq extends collectionNameReq {
  partition_names: string[]; // required, partition names
}
export interface PartitionData extends CollectionData {}

export interface ShowPartitionsResponse extends TimeStampArray {
  status: ResStatus;
  partition_names: string[];
  partitionIDs: number[];
  data: PartitionData[];
}
```
