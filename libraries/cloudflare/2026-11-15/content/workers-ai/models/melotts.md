---
title: melotts
description: MeloTTS is a high-quality multi-lingual text-to-speech library by MyShell.ai.
source_url: https://developers.cloudflare.com/workers-ai/models/melotts/
---

![MyShell logo](https://developers.cloudflare.com/_astro/myshell.6ROagMV2.svg)

# melotts

Text-to-Speech • MyShell

Model ID

`@cf/myshell-ai/melotts` Copy

- Cloudflare-hosted
- Planned deprecation
- Zero data retention

MeloTTS is a high-quality multi-lingual text-to-speech library by MyShell.ai.

| Model Info | |
| --- | --- |
| Planned Deprecation | 11/20/2026 |
| Zero data retention | Yes |
| Unit Pricing | $0.000205 per audio minute |

## Parameters

prompt

`string`requiredminLength: 1A text description of the audio you want to generate

lang

`string`default: enThe speech language (e.g., 'en' for English, 'fr' for French). Defaults to 'en' if not specified

▶Option 1{}

objectcontentType: application/json

Option 2

stringcontentType: audio/mpegformat: binary

The generated audio in MP3 format

## API Schemas (Raw)

Input [Open](https://developers.cloudflare.com/workers-ai/models/melotts/schema-input.json) [Download](https://developers.cloudflare.com/workers-ai/models/melotts/schema-input.json)

Output [Open](https://developers.cloudflare.com/workers-ai/models/melotts/schema-output.json) [Download](https://developers.cloudflare.com/workers-ai/models/melotts/schema-output.json)
