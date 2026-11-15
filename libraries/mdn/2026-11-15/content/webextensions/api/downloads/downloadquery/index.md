---
title: downloads.DownloadQuery
slug: Mozilla/Add-ons/WebExtensions/API/downloads/DownloadQuery
page-type: webextension-api-type
browser-compat: webextensions.api.downloads.DownloadQuery
sidebar: addonsidebar
---

The `DownloadQuery` type of the `downloads` API defines a set of parameters that can be used to search the downloads manager for a specific set of downloads.

This type is used for example in `downloads.search()` and `downloads.erase()`, as a query object to filter the set of `DownloadItems` to return or erase.

## Type

Values of this type are objects. They contain the following properties:

- `cookieStoreId` _(optional)_
  - : The cookie store ID of the [contextual identity](/en-US/docs/Mozilla/Add-ons/WebExtensions/Work_with_contextual_identities) in which the download took place. See [Work with contextual identities](/en-US/docs/Mozilla/Add-ons/WebExtensions/Work_with_contextual_identities) for more information.
- `query` _(optional)_
  - : An `array` of `string`s. Include only `DownloadItems` whose `filename` or `url` contains all of the given strings. You can also include terms beginning with a dash (-) — these terms **must not** be contained in the item's `filename` or `url` for it to be included.
- `startedBefore` _(optional)_
  - : A `DownloadTime`. Include only `DownloadItems` that started before the given time.
- `startedAfter` _(optional)_
  - : A `DownloadTime`. Include only `DownloadItems` that started after the given time.
- `endedBefore` _(optional)_
  - : A `DownloadTime`. Include only `DownloadItems` that ended before the given time.
- `endedAfter` _(optional)_
  - : A `DownloadTime`. Include only `DownloadItems` that ended after the given time.
- `totalBytesGreater` _(optional)_
  - : A `number` representing a number of bytes. Include only `DownloadItems` whose `totalBytes` is greater than the given number.
- `totalBytesLess` _(optional)_
  - : A `number` representing a number of bytes. Include only `DownloadItems` whose `totalBytes` is less than the given number.
- `filenameRegex` _(optional)_
  - : A `string` representing a regular expression. Include only `DownloadItems` whose `filename` value matches the given regular expression.
- `urlRegex` _(optional)_
  - : A `string` representing a regular expression. Include only `DownloadItems` whose `url` value matches the given regular expression.
- `limit` _(optional)_
  - : An `integer` representing a number of results. Include only the specified number of `DownloadItems`.
- `orderBy` _(optional)_
  - : An `array` of `string`s representing `DownloadItem` properties the search results should be sorted by. For example, including `startTime` then `totalBytes` in the array would sort the `DownloadItems` by their start time, then total bytes — in ascending order. To specify sorting by a property in descending order, prefix it with a hyphen, for example `-startTime`.
- `id` _(optional)_
  - : An `integer` representing the ID of the `downloads.DownloadItem` you want to query.
- `url` _(optional)_
  - : A `string` representing the absolute URL that the download was initiated from, before any redirects.
- `filename` _(optional)_
  - : A string representing the absolute local path of the download file you want to query.
- `danger` _(optional)_
  - : A string representing a `downloads.DangerType` — include only `DownloadItems` with this `danger` value.
- `mime` _(optional)_
  - : A `string` representing a MIME type. Include only `DownloadItems` with this `mime` value.
- `startTime` _(optional)_
  - : A `string` representing an [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format time. Include only `DownloadItems` with this `startTime` value.
- `endTime` _(optional)_
  - : A `string` representing an [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format time. Include only `DownloadItems` with this `endTime` value.
- `state` _(optional)_
  - : A `string` representing a download `downloads.State` (`in_progress`, `interrupted`, or `complete`). Include only `DownloadItems` with this `state` value.
- `paused` _(optional)_
  - : A `boolean` that indicates whether a download is paused — i.e., has stopped reading data from the host, but kept the connection open (`true`), or not (`false`). Include only `DownloadItems` with this `paused` value.
- `error` _(optional)_
  - : A string representing a `downloads.InterruptReason` — a reason why a download was interrupted. Include only `DownloadItems` with this `error` value.
- `bytesReceived` _(optional)_
  - : A `number` representing the number of bytes received so far from the host, without considering file compression. Include only `DownloadItems` with this `bytesReceived` value.
- `totalBytes` _(optional)_
  - : A `number` representing the total number of bytes in the downloaded file, without considering file compression. Include only `DownloadItems` with this `totalBytes` value.
- `fileSize` _(optional)_
  - : `number`. Number of bytes in the whole file post-decompression, or -1 if unknown. A `number` representing the total number of bytes in the file after decompression. Include only `DownloadItems` with this `fileSize` value.
- `exists` _(optional)_
  - : A `boolean` indicating whether a downloaded file still exists (`true`) or not (`false`). Include only `DownloadItems` with this `exists` value.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.downloads.DownloadQuery`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/downloads/DownloadQuery#browser_compatibility>_

> [!NOTE]
> This API is based on Chromium's [`chrome.downloads`](https://developer.chrome.com/docs/extensions/reference/api/downloads#type-DownloadQuery) API.

<!--
// Copyright 2015 The Chromium Authors. All rights reserved.
//
// Redistribution and use in source and binary forms, with or without
// modification, are permitted provided that the following conditions are
// met:
//
//    * Redistributions of source code must retain the above copyright
// notice, this list of conditions and the following disclaimer.
//    * Redistributions in binary form must reproduce the above
// copyright notice, this list of conditions and the following disclaimer
// in the documentation and/or other materials provided with the
// distribution.
//    * Neither the name of Google Inc. nor the names of its
// contributors may be used to endorse or promote products derived from
// this software without specific prior written permission.
//
// THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
// "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
// LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
// A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
// OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
// SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
// LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
// DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
// THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
// (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
// OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
-->
