---
title: stable-diffusion-xl-lightning
description: SDXL-Lightning is a lightning-fast text-to-image generation model. It can generate high-quality 1024px images in a few steps.
source_url: https://developers.cloudflare.com/workers-ai/models/stable-diffusion-xl-lightning/
---

![ByteDance logo](https://developers.cloudflare.com/_astro/bytedance.T1uiROQ6.svg)

# stable-diffusion-xl-lightning

Beta

Text-to-Image • ByteDance

Model ID

`@cf/bytedance/stable-diffusion-xl-lightning` Copy

- Cloudflare-hosted
- Planned deprecation
- Zero data retention

SDXL-Lightning is a lightning-fast text-to-image generation model. It can generate high-quality 1024px images in a few steps.

| Model Info | |
| --- | --- |
| Planned Deprecation | 11/20/2026 |
| More information | [link ↗](https://huggingface.co/ByteDance/SDXL-Lightning) |
| Zero data retention | Yes |
| Beta | Yes |
| Unit Pricing | $0.00 per step |

## Parameters

prompt

`string`requiredminLength: 1A text description of the image you want to generate

negative\_prompt

`string`Text describing elements to avoid in the generated image

height

`integer`minimum: 256maximum: 2048The height of the generated image in pixels

width

`integer`minimum: 256maximum: 2048The width of the generated image in pixels

▶image\[]

`array`For use with img2img tasks. An array of integers that represent the image data constrained to 8-bit unsigned integer values

image\_b64

`string`For use with img2img tasks. A base64-encoded string of the input image

▶mask\[]

`array`An array representing An array of integers that represent mask image data for inpainting constrained to 8-bit unsigned integer values

num\_steps

`integer`default: 20maximum: 20The number of diffusion steps; higher values can improve quality but take longer

strength

`number`default: 1A value between 0 and 1 indicating how strongly to apply the transformation during img2img tasks; lower values make the output closer to the input image

guidance

`number`default: 7.5Controls how closely the generated image should adhere to the prompt; higher values make the image more aligned with the prompt

seed

`integer`Random seed for reproducibility of the image generation

The binding returns a `ReadableStream` with the output (check the model's output schema).

## API Schemas (Raw)

Input [Open](https://developers.cloudflare.com/workers-ai/models/stable-diffusion-xl-lightning/schema-input.json) [Download](https://developers.cloudflare.com/workers-ai/models/stable-diffusion-xl-lightning/schema-input.json)

Output [Open](https://developers.cloudflare.com/workers-ai/models/stable-diffusion-xl-lightning/schema-output.json) [Download](https://developers.cloudflare.com/workers-ai/models/stable-diffusion-xl-lightning/schema-output.json)
