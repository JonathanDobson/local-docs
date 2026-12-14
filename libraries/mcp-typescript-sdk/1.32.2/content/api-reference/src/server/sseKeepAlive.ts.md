---
title: "src/server/sseKeepAlive.ts"
source_url: https://github.com/modelcontextprotocol/typescript-sdk/blob/1.32.2/src/server/sseKeepAlive.ts
---

# `src/server/sseKeepAlive.ts` (modelcontextprotocol/typescript-sdk 1.32.2)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/1.32.2/src/server/sseKeepAlive.ts

```ts
/** Default interval between SSE keep-alive comment frames. */
export const DEFAULT_SSE_KEEP_ALIVE_MS = 15_000;

const MAX_TIMER_DELAY_MS = 2 ** 31 - 1;

/** Arms an unref'd timer, or disables keep-alive for invalid delays. */
export function armSseKeepAlive(intervalMs: number, onTick: () => void): ReturnType<typeof setInterval> | undefined {
    if (!Number.isFinite(intervalMs) || intervalMs < 1) {
        return undefined;
    }

    const timer = setInterval(onTick, Math.min(intervalMs, MAX_TIMER_DELAY_MS));
    (timer as { unref?: () => void }).unref?.();
    return timer;
}
```
