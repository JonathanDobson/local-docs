---
title: downloads
slug: Mozilla/Add-ons/WebExtensions/API/downloads
page-type: webextension-api
browser-compat: webextensions.api.downloads
sidebar: addonsidebar
---

Enables extensions to interact with the browser's download manager. You can use this API module to download files, cancel, pause, resume downloads, and show downloaded files in the file manager.

To use this API you need to have the "downloads" [API permission](/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json/permissions#api_permissions) specified in your [manifest.json](/en-US/docs/Mozilla/Add-ons/WebExtensions/manifest.json) file.

## Types

- `downloads.FilenameConflictAction`
  - : Defines options for what to do if the name of a downloaded file conflicts with an existing file.
- `downloads.InterruptReason`
  - : Defines a set of possible reasons why a download was interrupted.
- `downloads.DangerType`
  - : Defines a set of common warnings of possible dangers associated with downloadable files.
- `downloads.State`
  - : Defines different states that a current download can be in.
- `downloads.DownloadItem`
  - : Represents a downloaded file.
- `downloads.StringDelta`
  - : Represents the difference between two strings.
- `downloads.DoubleDelta`
  - : Represents the difference between two doubles.
- `downloads.BooleanDelta`
  - : Represents the difference between two booleans.
- `downloads.DownloadTime`
  - : Represents the time a download took to complete.
- `downloads.DownloadQuery`
  - : Defines a set of parameters that can be used to search the downloads manager for a specific set of downloads.

## Functions

- `downloads.download()`
  - : Downloads a file, given its URL and other optional preferences.
- `downloads.search()`
  - : Queries the `DownloadItems` available in the browser's downloads manager, and returns those that match the specified search criteria.
- `downloads.pause()`
  - : Pauses a download.
- `downloads.resume()`
  - : Resumes a paused download.
- `downloads.cancel()`
  - : Cancels a download.
- `downloads.getFileIcon()`
  - : Retrieves an icon for the specified download.
- `downloads.open()`
  - : Opens the downloaded file with its associated application.
- `downloads.show()`
  - : Opens the platform's file manager application to show the downloaded file in its containing folder.
- `downloads.showDefaultFolder()`
  - : Opens the platform's file manager application to show the default downloads folder.
- `downloads.erase()`
  - : Erases matching `DownloadItems` from the browser's download history, without deleting the downloaded files from disk.
- `downloads.removeFile()`
  - : Removes a downloaded file from disk, but not from the browser's download history.
- `downloads.acceptDanger()`
  - : Prompts the user to accept or cancel a dangerous download.
- `downloads.setShelfEnabled()`
  - : Enables or disables the gray shelf at the bottom of every window associated with the current browser profile. The shelf will be disabled as long as at least one extension has disabled it.

## Events

- `downloads.onCreated`
  - : Fires with the `DownloadItem` object when a download begins.
- `downloads.onErased`
  - : Fires with the `downloadId` when a download is erased from history.
- `downloads.onChanged`
  - : When any of a `DownloadItem`'s properties except `bytesReceived` changes, this event fires with the `downloadId` and an object containing the properties that changed.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `webextensions.api.downloads`); see the live page: <https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/API/downloads#browser_compatibility>_

> [!NOTE]
> This API is based on Chromium's [`chrome.downloads`](https://developer.chrome.com/docs/extensions/reference/api/downloads) API.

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
