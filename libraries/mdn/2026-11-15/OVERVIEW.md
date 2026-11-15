# MDN Web Docs — selected Web APIs (snapshot 2026-11-15)

English MDN Web Docs pages for eight areas of the web platform: the Fetch API,
Service Worker API, Push API, Notifications API, Background Synchronization API,
Web Animations API, the `HTMLMediaElement` interface, and browser extensions
(WebExtensions). MDN is a living document with no releases, so this set is a
snapshot of the [`mdn/content`](https://github.com/mdn/content) `main` branch at
commit `bbab8819f2226fc65cd5f38112856e0dc8010471` (2026-11-15). The folder list
matches the user's `~/.mavis/docs.local/mdn-*` mirror. Pages are MDN's own
Markdown source; KumaScript macros were rendered to plain Markdown (see
`manifest.json` `notes`). **Browser-compatibility and specification tables are not
included**: each page ends with a note naming its `browser-compat` key and a link to
the live page.

## Layout

Every page is `<folder>/index.md`, one folder per interface member, with MDN's
lower-case folder names (`request/clone/`, `notification/notification/` = the
constructor, `pushmanager/subscribe/`, `htmlmediaelement/play/`, events end in
`_event/`, static methods in `_static/`). Front matter has `title`, `slug` (the live
URL path under `https://developer.mozilla.org/en-US/docs/`), `page-type`
(`web-api-overview`, `web-api-interface`, `web-api-instance-method`, `guide`,
`webextension-api-function`, …), `status` (`experimental`, `deprecated`,
`non-standard`) and `browser-compat`.

| Folder | Holds |
|---|---|
| `content/web-api-reference/fetch/` | `fetch_api/` (overview, `using_fetch/`, `using_deferred_fetch/`), `request/`, `response/`, `headers/` |
| `content/web-api-reference/service-worker/` | `service_worker_api/` (overview, `using_service_workers/`), `serviceworkercontainer/` (`navigator.serviceWorker`), `serviceworkerregistration/`, `serviceworker/`, `serviceworkerglobalscope/` (all SW events: `install`, `activate`, `fetch`, `push`, `sync`, `notificationclick`, …), `fetchevent/`, `extendableevent/`, `installevent/`, `extendablemessageevent/`, `cache/`, `cachestorage/`, `client/`, `clients/`, `windowclient/`, `navigationpreloadmanager/` |
| `content/web-api-reference/push/` | `push_api/` (overview, `best_practices/`), `pushmanager/`, `pushsubscription/`, `pushsubscriptionoptions/`, `pushevent/`, `pushmessagedata/` |
| `content/web-api-reference/notifications/` | `notifications_api/` (overview, `using_the_notifications_api/`), `notification/`, `notificationevent/` |
| `content/web-api-reference/background-sync/` | `background_synchronization_api/`, `syncmanager/`, `syncevent/` |
| `content/web-api-reference/web-animations/` | `web_animations_api/` (overview, `using_the_web_animations_api/`, `web_animations_api_concepts/`, `keyframe_formats/`, `tips/`), `animation/`, `keyframeeffect/`, `animationtimeline/`, `documenttimeline/`, `animationevent/` |
| `content/web-api-reference/html-media-element/` | `htmlmediaelement/` — the interface plus every property, method and event (shared by `<audio>` and `<video>`) |
| `content/webextensions/` | MDN's whole `Mozilla/Add-ons/WebExtensions` tree: `api/` (51 JavaScript API namespaces: `tabs/`, `runtime/`, `storage/`, `scripting/`, `webrequest/`, `declarativenetrequest/`, `menus/`, `userscripts/`, …), `manifest.json/` (one folder per manifest key), and guides/tutorials (`your_first_webextension/`, `content_scripts/`, `background_scripts/`, `native_messaging/`, `chrome_incompatibilities/`, …) |

Search labels everything under `web-api-reference/` and `webextensions/api/` as
API reference; the WebExtensions guides and `manifest.json/` key pages count as guides.

## Where to look for…

| Task | File(s) |
|---|---|
| Making requests with `fetch()`, handling errors, streaming, `AbortSignal`, CORS modes | `web-api-reference/fetch/fetch_api/using_fetch/index.md` |
| Request settings (`cache`, `credentials`, `mode`, `keepalive`, `duplex`, `signal`) — one page per property; the `RequestInit` options dictionary page itself is not in this set | `web-api-reference/fetch/request/<property>/` (e.g. `request/cache/`, `request/credentials/`), constructor at `request/request/` |
| Reading a response body (`json()`, `text()`, `blob()`, `bytes()`, `body`), `Response.json()` static | `web-api-reference/fetch/response/` (`json/`, `json_static/`, `body/`, …) |
| Deferred requests with `fetchLater()` | `web-api-reference/fetch/fetch_api/using_deferred_fetch/index.md` |
| Registering a service worker, lifecycle, `skipWaiting()`, update flow | `service-worker/service_worker_api/using_service_workers/index.md`, `serviceworkercontainer/register/`, `serviceworkerglobalscope/skipwaiting/` |
| Intercepting requests (`respondWith()`), offline caching | `service-worker/fetchevent/respondwith/`, `service-worker/cache/`, `service-worker/cachestorage/` |
| Taking control of pages, messaging clients | `service-worker/clients/claim/`, `clients/matchall/`, `client/postmessage/` |
| Navigation preload | `service-worker/navigationpreloadmanager/` |
| Subscribing to push (`applicationServerKey`, `userVisibleOnly`), handling `push` events | `push/pushmanager/subscribe/`, `push/push_api/index.md`, `service-worker/serviceworkerglobalscope/push_event/` |
| Showing notifications, permission, `notificationclick` | `notifications/notifications_api/using_the_notifications_api/`, `notifications/notification/requestpermission_static/`, `service-worker/serviceworkerregistration/shownotification/`, `service-worker/serviceworkerglobalscope/notificationclick_event/` |
| Background sync (`SyncManager.register()`, `sync` event) | `background-sync/background_synchronization_api/index.md`, `background-sync/syncmanager/register/` |
| Animating from JS: keyframes, timing, `Element.animate()`, `commitStyles()`, `persist()` | `web-animations/web_animations_api/using_the_web_animations_api/`, `keyframe_formats/`, `web-animations/animation/` |
| Media playback: `play()` promise, autoplay, `currentTime`, `playbackRate`, media events | `html-media-element/htmlmediaelement/` (`play/`, `autoplay/`, `currenttime/`, `*_event/`) |
| Writing an extension: manifest keys, `manifest_version`, `browser_specific_settings` | `webextensions/manifest.json/`, `webextensions/your_first_webextension/` |
| Extension JS APIs (`tabs.query()`, `runtime.sendMessage()`, `storage.local`) | `webextensions/api/<namespace>/<function>/` |
| Chrome vs Firefox extension differences (`browser.*` vs `chrome.*`) | `webextensions/chrome_incompatibilities/`, `webextensions/build_a_cross_browser_extension/` |

## Version notes

No versions: MDN describes the current web platform. Instead watch each page's
`status:` front matter and the banner/badges rendered from it: _(experimental)_,
_(deprecated)_, _(non-standard)_. In this snapshot, for example:

- Experimental: `Response.textStream()` and `Request.textStream()`,
  `Request.targetAddressSpace`, `Request.isReloadNavigation`,
  `ServiceWorkerRegistration.periodicSync` / `backgroundFetch` / `paymentManager`,
  the `periodicsync` and Background Fetch service-worker events,
  `Notification.image` / `renotify` / `timestamp`, `HTMLMediaElement.loading`.
- Deprecated: `PushManager.register()` / `unregister()` / `registrations()` /
  `hasPermission()`, `PushSubscription.subscriptionId`, `FetchEvent.isReload`,
  `Notification.vibrate`, `HTMLMediaElement.controller` / `mediaGroup` /
  `seekToNextFrame()`.

Check real browser support on the live page (link at the bottom of each page)
before relying on an experimental feature.

## Search tips

- MDN names member pages "`Interface: member property`" / "`Interface: method() method`"
  / "`Interface: name event`"; searching `Response: json() method` or
  `ServiceWorkerGlobalScope: push event` lands directly on them.
- Service-worker events are documented on `ServiceWorkerGlobalScope`, not on the
  event interfaces (`FetchEvent`, `PushEvent`, `SyncEvent`, `NotificationEvent`
  describe the event object).
- `ServiceWorkerRegistration` is where push (`pushManager`), sync (`sync`) and
  `showNotification()` hang off a service worker.
- Constructors live in a folder named after the interface (`request/request/`,
  `notification/notification/`); static methods end in `_static`.
- WebExtensions: the namespace is `browser.*` (Firefox, promise-based); APIs are
  referenced as `tabs.query()`, `runtime.onMessage`, etc. `webextensions/api/menus/`
  is Firefox's name for Chrome's `contextMenus`.
- Inline cross-references render as plain code (`` `Request` ``); links point at
  live MDN paths (`/en-US/docs/Web/API/...`), not local files.
