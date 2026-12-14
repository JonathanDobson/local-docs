---
title: distilbert-sst-2-int8
description: Distilled BERT model that was finetuned on SST-2 for sentiment classification
source_url: https://developers.cloudflare.com/workers-ai/models/distilbert-sst-2-int8/
---

![HuggingFace logo](https://developers.cloudflare.com/_astro/huggingface.DMS-v5TA.svg)

# distilbert-sst-2-int8

Text Classification • HuggingFace

Model ID

`@cf/huggingface/distilbert-sst-2-int8` Copy

- Cloudflare-hosted
- Zero data retention

Distilled BERT model that was finetuned on SST-2 for sentiment classification

| Model Info | |
| --- | --- |
| More information | [link ↗](https://huggingface.co/Intel/distilbert-base-uncased-finetuned-sst-2-english-int8-static) |
| Zero data retention | Yes |
| Unit Pricing | $0.0263 per M input tokens |

## Usage

```ts
export interface Env {
  AI: Ai;
}

export default {
  async fetch(request, env): Promise<Response> {

    const response = await env.AI.run(
      "@cf/huggingface/distilbert-sst-2-int8",
      {
        text: "This pizza is great!",
      }
    );

    return Response.json(response);
  },
} satisfies ExportedHandler<Env>;
```

```py
API_BASE_URL = "https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/run/"
headers = {"Authorization": "Bearer {API_KEY}"}

def run(model, input):
    response = requests.post(f"{API_BASE_URL}{model}", headers=headers, json=input)
    return response.json()

output = run("@cf/huggingface/distilbert-sst-2-int8", { "text": "This pizza is great!" })
print(output)
```

```sh
curl https://api.cloudflare.com/client/v4/accounts/$CLOUDFLARE_ACCOUNT_ID/ai/run/@cf/huggingface/distilbert-sst-2-int8  \
  -X POST  \
  -H "Authorization: Bearer $CLOUDFLARE_API_TOKEN"  \
  -d '{ "text": "This pizza is great!" }'
```

## Parameters

text

`string`requiredminLength: 1The text that you want to classify

type

`array`

contentType

`application/json`

description

`An array of classification results for the input text`

items

`[object Object]`

## API Schemas (Raw)

Input [Open](https://developers.cloudflare.com/workers-ai/models/distilbert-sst-2-int8/schema-input.json) [Download](https://developers.cloudflare.com/workers-ai/models/distilbert-sst-2-int8/schema-input.json)

Output [Open](https://developers.cloudflare.com/workers-ai/models/distilbert-sst-2-int8/schema-output.json) [Download](https://developers.cloudflare.com/workers-ai/models/distilbert-sst-2-int8/schema-output.json)
