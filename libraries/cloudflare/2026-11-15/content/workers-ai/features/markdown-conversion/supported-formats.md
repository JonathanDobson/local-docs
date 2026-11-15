---
title: Supported Formats
description: View the list of file formats supported by Workers AI Markdown Conversion.
source_url: https://developers.cloudflare.com/workers-ai/features/markdown-conversion/supported-formats/
last_updated: Apr 21, 2026
---

# Supported Formats

This list shows all rich-content formats that are currently supported for Markdown conversion and is updated frequently:

Format | | | | | File extensions | | | | | Mime Types | | | |

| PDF Documents | | | | | `.pdf` | | | | | `application/pdf` | | | | |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Images <sup>1</sup> | | | | | `.jpeg`, `.jpg`, `.png`, `.webp`, `.svg`, `.gif`, `.bmp` | | | | | `image/jpeg`, `image/png`, `image/webp`, `image/svg+xml`, `image/gif`, `image/bmp` | | | | |
| HTML Documents | | | | | `.html`, `.htm` | | | | | `text/html` | | | | |
| XML Documents | | | | | `.xml` | | | | | `application/xml` | | | | |
| Microsoft Office Documents | | | | | `.xlsx`, `.xlsm`, `.xlsb`, `.xls`, `.et`, `.docx` | | | | | `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`, `application/vnd.ms-excel.sheet.macroenabled.12`, `application/vnd.ms-excel.sheet.binary.macroenabled.12`, `application/vnd.ms-excel`, `application/vnd.openxmlformats-officedocument.wordprocessingml.document` | | | | |
| Open Document Format | | | | | `.ods`, `.odt` | | | | | `application/vnd.oasis.opendocument.spreadsheet`, `application/vnd.oasis.opendocument.text` | | | | |
| CSV | | | | | `.csv` | | | | | `text/csv` | | | | |
| Apple Documents | | | | | `.numbers` | | | | | `application/vnd.apple.numbers` | | | | |

<sup>1</sup> Image conversion uses two Workers AI models for object detection and summarization. See [Workers AI pricing](https://developers.cloudflare.com/workers-ai/features/markdown-conversion/#pricing) for more details.
