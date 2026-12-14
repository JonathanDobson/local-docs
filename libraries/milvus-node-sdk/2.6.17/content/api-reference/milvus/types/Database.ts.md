---
title: "milvus/types/Database.ts"
source_url: https://github.com/milvus-io/milvus-sdk-node/blob/v2.6.17/milvus/types/Database.ts
---

# `milvus/types/Database.ts` (milvus-io/milvus-sdk-node v2.6.17)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/milvus-io/milvus-sdk-node/blob/v2.6.17/milvus/types/Database.ts

```ts
import { GrpcTimeOut, resStatusResponse, KeyValuePair } from './Common';
import { Properties } from './';

// base
export interface databaseReq extends GrpcTimeOut {
  db_name: string; // required, database name
}

// request
export interface CreateDatabaseRequest extends databaseReq {
  properties?: Properties; // optional, properties
}
export interface DropDatabasesRequest extends databaseReq {}
export interface DescribeDatabaseRequest extends databaseReq {}

// response
export interface ListDatabasesRequest extends GrpcTimeOut {}
export interface ListDatabasesResponse extends resStatusResponse {
  db_names: string[]; // database names
  db_ids: string[]; // database ids
  created_timestamp: string[]; // created timestamps
}
export interface DescribeDatabaseResponse extends resStatusResponse {
  db_name: string; // database name
  dbID: number; // database id
  created_timestamp: number; // created timestamp
  properties: KeyValuePair[]; // properties
}
export interface AlterDatabaseRequest extends GrpcTimeOut {
  db_name: string; // database name
  db_id?: string; // database id
  properties: Properties;
  delete_keys?: string[];
}

export interface DropDatabasePropertiesRequest extends GrpcTimeOut {
  db_name: string; // database name
  properties: string[]; // deleted properties
}
export interface AlterDatabaseResponse extends resStatusResponse {}
```
