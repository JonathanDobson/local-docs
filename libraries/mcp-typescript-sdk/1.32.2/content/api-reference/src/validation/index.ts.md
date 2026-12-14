---
title: "src/validation/index.ts"
source_url: https://github.com/modelcontextprotocol/typescript-sdk/blob/1.32.2/src/validation/index.ts
---

# `src/validation/index.ts` (modelcontextprotocol/typescript-sdk 1.32.2)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/1.32.2/src/validation/index.ts

````ts
/**
 * JSON Schema validation
 *
 * This module provides configurable JSON Schema validation for the MCP SDK.
 * Choose a validator based on your runtime environment:
 *
 * - AjvJsonSchemaValidator: Best for Node.js (default, fastest)
 *   Import from: @modelcontextprotocol/sdk/validation/ajv
 *   Requires peer dependencies: ajv, ajv-formats
 *
 * - CfWorkerJsonSchemaValidator: Best for edge runtimes
 *   Import from: @modelcontextprotocol/sdk/validation/cfworker
 *   Requires peer dependency: @cfworker/json-schema
 *
 * @example
 * ```typescript
 * // For Node.js with AJV
 * import { AjvJsonSchemaValidator } from '@modelcontextprotocol/sdk/validation/ajv';
 * const validator = new AjvJsonSchemaValidator();
 *
 * // For Cloudflare Workers
 * import { CfWorkerJsonSchemaValidator } from '@modelcontextprotocol/sdk/validation/cfworker';
 * const validator = new CfWorkerJsonSchemaValidator();
 * ```
 *
 * @module validation
 */

// Core types only - implementations are exported via separate entry points
export type { JsonSchemaType, JsonSchemaValidator, JsonSchemaValidatorResult, jsonSchemaValidator } from './types.js';
````
