---
title: "examples/nextjs/app/api/auth/logout/route.ts"
source_url: https://github.com/milvus-io/milvus-sdk-node/blob/v2.6.17/examples/nextjs/app/api/auth/logout/route.ts
---

# `examples/nextjs/app/api/auth/logout/route.ts` (milvus-io/milvus-sdk-node v2.6.17)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/milvus-io/milvus-sdk-node/blob/v2.6.17/examples/nextjs/app/api/auth/logout/route.ts

```ts
import { NextResponse } from 'next/server';
import { cookies } from 'next/headers';

export async function GET(request: Request) {
  const response = NextResponse.redirect(new URL('/login', request.url));
  
  // Clear all auth cookies
  response.cookies.delete('clientId');
  response.cookies.delete('milvus_address');
  response.cookies.delete('milvus_token');
  
  return response;
}
```
