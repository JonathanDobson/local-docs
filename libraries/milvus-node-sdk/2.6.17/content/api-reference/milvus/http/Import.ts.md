---
title: "milvus/http/Import.ts"
source_url: https://github.com/milvus-io/milvus-sdk-node/blob/v2.6.17/milvus/http/Import.ts
---

# `milvus/http/Import.ts` (milvus-io/milvus-sdk-node v2.6.17)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/milvus-io/milvus-sdk-node/blob/v2.6.17/milvus/http/Import.ts

```ts
import { HttpBaseClient } from '../HttpClient';
import {
  Constructor,
  FetchOptions,
  HttpBaseReq,
  HttpImportListResponse,
  HttpImportCreateReq,
  HttpImportCreateResponse,
  HttpImportProgressReq,
} from '../types';

/**
 *
 * @param {Constructor<HttpBaseClient>} Base - The base class to be extended.
 * @returns {class} - The extended class with additional methods for collection management.
 *
 * @method listImportJobs - Lists all import jobs.
 * @method createImportJobs - Creates new import jobs.
 * @method getImportJobProgress - Retrieves the progress of an import job.
 */
export function Import<T extends Constructor<HttpBaseClient>>(Base: T) {
  return class extends Base {
    get importPrefix() {
      return '/vectordb/jobs/import';
    }

    async listImportJobs(params: HttpBaseReq, options?: FetchOptions) {
      const url = `${this.importPrefix}/list`;
      return await this.POST<HttpImportListResponse>(url, params, options);
    }

    async createImportJobs(
      params: HttpImportCreateReq,
      options?: FetchOptions
    ) {
      const url = `${this.importPrefix}/create`;
      return await this.POST<HttpImportCreateResponse>(url, params, options);
    }

    async getImportJobProgress(
      params: HttpImportProgressReq,
      options?: FetchOptions
    ) {
      const url = `${this.importPrefix}/get_progress`;
      return await this.POST<HttpImportCreateResponse>(url, params, options);
    }
  };
}
```
