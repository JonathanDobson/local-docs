---
title: "src/base/ApiResponse.ts"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/src/base/ApiResponse.ts
---

# `src/base/ApiResponse.ts` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/src/base/ApiResponse.ts

```ts
/**
 * API Response wrapper containing HTTP metadata
 *
 * This interface is returned by *WithHttpInfo methods and provides access to:
 * - The response data (resource instance, page, or boolean)
 * - HTTP status code
 * - Response headers
 */
export interface ApiResponse<T> {
  /**
   * The response data
   * - For create/fetch/update: Resource instance
   * - For delete/remove: boolean indicating success
   * - For page: Page object
   */
  body: T;

  /**
   * HTTP status code from the response
   * - 200: Success (fetch, update)
   * - 201: Created (create)
   * - 204: No Content (delete)
   * - 4xx/5xx: Error responses
   */
  statusCode: number;

  /**
   * Response headers as key-value pairs
   * Common headers include:
   * - Content-Type
   * - X-RateLimit-Remaining
   * - X-RateLimit-Limit
   * - X-Request-ID
   */
  headers: Record<string, string>;
}
```
