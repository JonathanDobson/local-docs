---
title: Variables and Secrets
description: "Variables and secrets are bound as follows:"
source_url: https://developers.cloudflare.com/workers/testing/miniflare/core/variables-secrets/
last_updated: Jan 28, 2026
---

# Variables and Secrets

## Bindings

Variables and secrets are bound as follows:

```js
const mf = new Miniflare({
	bindings: {
		KEY1: "value1",
		KEY2: "value2",
	},
});
```

## Text and Data Blobs

Text and data blobs can be loaded from files. File contents will be read and bound as `string`s and `ArrayBuffer`s respectively.

```js
const mf = new Miniflare({
	textBlobBindings: { TEXT: "text.txt" },
	dataBlobBindings: { DATA: "data.bin" },
});
```

## Globals

Injecting arbitrary globals is not supported by [workerd ↗︎](https://github.com/cloudflare/workerd). If you're using a service Worker, bindings will be injected as globals, but these must be JSON-serializable.
