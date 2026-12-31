# MDN Web Docs — HTML, HTTP, JavaScript, ARIA, selected Web APIs (snapshot 2026-11-15)

English MDN Web Docs pages about the web platform: HTML (elements, attributes,
forms), HTTP (headers, status codes, methods, caching, cookies, CSP, CORS), the
Learn section about web forms, parts of the JavaScript guide and reference, selected Web APIs (Fetch, FormData, URL, History,
View Transitions, IntersectionObserver, Web Storage, EventSource, Streams,
AbortController, Page Visibility, Web Crypto, Service Worker, Push, Notifications,
Background Synchronization, Web Animations, `HTMLMediaElement`), ARIA, 14 CSS pages, and
browser extensions (WebExtensions). MDN is a living document with no releases, so this set is a
snapshot of the [`mdn/content`](https://github.com/mdn/content) `main` branch at
commit `bbab8819f2226fc65cd5f38112856e0dc8010471` (2026-11-15). The first eight
sections match the user's `~/.mavis/docs.local/mdn-*` mirror; HTML, HTTP, forms, JavaScript, ARIA, CSS
and the other Web APIs were added on 2026-12-31 from the same commit. Pages are MDN's own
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
| `content/html/reference/` | `elements/<tag>/` (`input/<type>/` for each input type, `meta/name/`, `script/type/`, `heading_elements/` for `<h1>`–`<h6>`), `attributes/` (`required/`, `pattern/`, `autocomplete/`, `rel/`, …), `global_attributes/` (`popover/`, `inert/`, `hidden/`, `data-_star_/`, …) |
| `content/html/guides/`, `content/html/how_to/` | Constraint validation, responsive images, content categories, date and time formats; how-to pages (data attributes, fast-loading pages, …) |
| `content/learn-forms/` | MDN's Learn section about web forms, one folder per lesson, plus `html_forms/` ("Forms and buttons in HTML") |
| `content/http/reference/` | `headers/<name>/` (`content-security-policy/<directive>/` for each CSP directive), `status/<code>/`, `methods/<name>/` |
| `content/http/guides/` | `caching/`, `cookies/`, `csp/`, `cors/` (with `errors/` for each CORS error message), `redirections/`, `conditional_requests/`, `authentication/`, `mime_types/`, … |
| `content/javascript/guide/` | The JavaScript guide: `modules/`, `using_promises/`, `functions/`, `working_with_objects/`, `equality_comparisons_and_sameness/`, … |
| `content/javascript/reference/` | `global_objects/` with `string/`, `array/`, `promise/`, `date/`, `intl/`, `json/`, `map/`, `set/`, `error/`, `object/`, `number/`, `math/` (one folder per member), `encodeuricomponent/`, `encodeuri/`, `decodeuricomponent/`, `decodeuri/`; `operators/` and `statements/` (`async_function/`, `await/`, `import/`, `export/`, `optional_chaining/`, `nullish_coalescing/`, …) |
| `content/web-api-reference/structured-clone/` | `window/structuredclone/`, `web_workers_api/structured_clone_algorithm/` |
| `content/security/` | Short implementation guides: `cookies/`, `cors/`, `csp/` |
| `content/css/` | Only `at-rules/view-transition/`, `at-rules/media/prefers-color-scheme/`, `at-rules/media/prefers-reduced-motion/`, `properties/aspect-ratio/`, `properties/object-fit/`, `selectors/invalid/`, `selectors/user-invalid/`, `properties/view-transition-name/`, `properties/view-transition-class/`, `selectors/view-transition/` and `selectors/view-transition-{group,image-pair,old,new}/` |
| `content/accessibility/aria/` | `reference/roles/<name>_role/`, `reference/attributes/aria-<name>/`, `guides/live_regions/`, `guides/techniques/`, `guides/multipart_labels/` |
| `content/glossary/` | Only `truthy/` and `falsy/` |
| `content/web-api-reference/forms/` | `formdata/`, `formdataevent/`, `submitevent/`, `htmlformelement/`, `htmlinputelement/`, `htmldialogelement/`, `validitystate/` |
| `content/web-api-reference/url/` | `url/`, `url_api/`, `urlsearchparams/` |
| `content/web-api-reference/history/` | `history/`, `history_api/` (with a single-page-app guide), `popstateevent/`, `hashchangeevent/`, `window/` (the events) |
| `content/web-api-reference/view-transitions/` | `view_transition_api/` (overview and guides), `viewtransition/`, `viewtransitiontypeset/`, `pageswapevent/`, `pagerevealevent/`, `document/startviewtransition/` |
| `content/web-api-reference/intersection-observer/` | `intersection_observer_api/`, `intersectionobserver/`, `intersectionobserverentry/` |
| `content/web-api-reference/web-storage/` | `web_storage_api/`, `storage/`, `storageevent/`, `window/localstorage/`, `window/sessionstorage/`, `window/storage_event/` |
| `content/web-api-reference/server-sent-events/` | `server-sent_events/` (guides), `eventsource/`, `messageevent/` |
| `content/web-api-reference/streams/` | `streams_api/` (guides), `readablestream/`, `writablestream/`, `transformstream/`, their readers, writers and controllers, `textdecoderstream/`, `textencoderstream/` |
| `content/web-api-reference/abort/` | `abortcontroller/`, `abortsignal/` (`timeout_static/`, `any_static/`, …) |
| `content/web-api-reference/online-offline/` | `navigator/online/`, `window/online_event/`, `window/offline_event/` |
| `content/web-api-reference/page-visibility/` | `page_visibility_api/`, `document/visibilitychange_event/`, `document/visibilitystate/`, `document/hidden/`, `window/pagehide_event/`, `window/pageshow_event/`, `window/beforeunload_event/`, `pagetransitionevent/`, `beforeunloadevent/` |
| `content/web-api-reference/web-crypto/` | `web_crypto_api/`, `crypto/` (`randomuuid/`, `getrandomvalues/`), `subtlecrypto/` (`digest/`, `sign/`, `encrypt/`, …), `cryptokey/`, `cryptokeypair/` |
| `content/web-api-reference/cookies/` | `document/cookie/` |
| `content/web-api-reference/fetch/` | `fetch_api/` (overview, `using_fetch/`, `using_deferred_fetch/`), `request/`, `response/`, `headers/`, `requestinit/` (all `fetch()` options on one page), `window/fetch/` |
| `content/web-api-reference/service-worker/` | `service_worker_api/` (overview, `using_service_workers/`), `serviceworkercontainer/` (`navigator.serviceWorker`), `serviceworkerregistration/`, `serviceworker/`, `serviceworkerglobalscope/` (all SW events: `install`, `activate`, `fetch`, `push`, `sync`, `notificationclick`, …), `fetchevent/`, `extendableevent/`, `installevent/`, `extendablemessageevent/`, `cache/`, `cachestorage/`, `client/`, `clients/`, `windowclient/`, `navigationpreloadmanager/` |
| `content/web-api-reference/push/` | `push_api/` (overview, `best_practices/`), `pushmanager/`, `pushsubscription/`, `pushsubscriptionoptions/`, `pushevent/`, `pushmessagedata/` |
| `content/web-api-reference/notifications/` | `notifications_api/` (overview, `using_the_notifications_api/`), `notification/`, `notificationevent/` |
| `content/web-api-reference/background-sync/` | `background_synchronization_api/`, `syncmanager/`, `syncevent/` |
| `content/web-api-reference/web-animations/` | `web_animations_api/` (overview, `using_the_web_animations_api/`, `web_animations_api_concepts/`, `keyframe_formats/`, `tips/`), `animation/`, `keyframeeffect/`, `animationtimeline/`, `documenttimeline/`, `animationevent/` |
| `content/web-api-reference/html-media-element/` | `htmlmediaelement/` — the interface plus every property, method and event (shared by `<audio>` and `<video>`) |
| `content/webextensions/` | MDN's whole `Mozilla/Add-ons/WebExtensions` tree: `api/` (51 JavaScript API namespaces: `tabs/`, `runtime/`, `storage/`, `scripting/`, `webrequest/`, `declarativenetrequest/`, `menus/`, `userscripts/`, …), `manifest.json/` (one folder per manifest key), and guides/tutorials (`your_first_webextension/`, `content_scripts/`, `background_scripts/`, `native_messaging/`, `chrome_incompatibilities/`, …) |

Search labels everything under `web-api-reference/` and `webextensions/api/` as
API reference; everything else, including the HTML, HTTP and CSS reference, counts as
guides. Members of `Window`, `Document` and `Navigator` are filed in the section they
belong to; the rest of those interfaces is not in this set.

## Where to look for…

| Task | File(s) |
|---|---|
| What is sent when a form is submitted: the `name` attribute, unchecked boxes, disabled fields | `html/reference/elements/input/index.md` (`name`), `html/reference/elements/input/checkbox/index.md`, `learn-forms/sending_and_retrieving_form_data/index.md`, `web-api-reference/forms/formdata/formdata/index.md` |
| Which button submits, `formaction`, `formmethod` | `html/reference/elements/button/index.md` |
| Form validation (`required`, `pattern`, `setCustomValidity()`, `novalidate`) | `learn-forms/form_validation/index.md`, `html/guides/constraint_validation/index.md`, `web-api-reference/forms/validitystate/` |
| Dialogs: `showModal()`, closing with Esc, `closedby` | `html/reference/elements/dialog/index.md`, `web-api-reference/forms/htmldialogelement/` |
| Images: `srcset`, `sizes`, `loading`, `alt` | `html/reference/elements/img/index.md`, `html/guides/responsive_images/index.md` |
| Scripts: `async`, `defer`, modules | `html/reference/elements/script/index.md` |
| HTTP caching, `no-cache` against `no-store`, `stale-while-revalidate` | `http/guides/caching/index.md`, `http/reference/headers/cache-control/index.md` |
| Cookies: `HttpOnly`, `SameSite`, `Secure`, `Max-Age` | `http/guides/cookies/index.md`, `http/reference/headers/set-cookie/index.md`, `web-api-reference/cookies/document/cookie/index.md` |
| `async`/`await`, promises, `Promise.all()` | `javascript/reference/statements/async_function/index.md`, `javascript/guide/using_promises/index.md`, `javascript/reference/global_objects/promise/` |
| `import` and `export` | `javascript/guide/modules/index.md`, `javascript/reference/statements/import/index.md` |
| Length of a text, emoji and code units | `javascript/reference/global_objects/string/length/index.md` |
| Dates and numbers in the reader's language | `javascript/reference/global_objects/intl/` |
| Content Security Policy, nonces | `http/guides/csp/index.md`, `http/reference/headers/content-security-policy/` |
| CORS, preflight requests, an error message in the console | `http/guides/cors/index.md`, `http/guides/cors/errors/` |
| What a status code means | `http/reference/status/<code>/index.md` |
| View transitions, in one page and between pages | `web-api-reference/view-transitions/view_transition_api/using/index.md`, `css/at-rules/view-transition/index.md`; one element on its own: `css/properties/view-transition-name/index.md` |
| Telling a screen reader about a change: `role="status"`, `role="alert"`, `aria-live` | `accessibility/aria/guides/live_regions/index.md`, `accessibility/aria/reference/roles/status_role/index.md`, `.../alert_role/index.md`, `accessibility/aria/reference/attributes/aria-live/index.md` |
| Which values count as false in an `if` | `glossary/falsy/index.md`, `glossary/truthy/index.md` |
| Putting text safely in a URL | `javascript/reference/global_objects/encodeuricomponent/index.md` |
| Objects: keys, entries, merging, freezing | `javascript/reference/global_objects/object/` (`keys/`, `entries/`, `assign/`, `freeze/`) |
| Rounding, text to number, rounding errors | `javascript/reference/global_objects/math/`, `.../number/` (`tofixed/`, `parseint/`, `epsilon/`) |
| Server-sent events | `web-api-reference/server-sent-events/server-sent_events/using_server-sent_events/index.md` |
| Making requests with `fetch()`, handling errors, streaming, `AbortSignal`, CORS modes | `web-api-reference/fetch/fetch_api/using_fetch/index.md` |
| Request settings (`cache`, `credentials`, `mode`, `keepalive`, `duplex`, `signal`) — all options on one page, and one page per property | `web-api-reference/fetch/requestinit/index.md`, `web-api-reference/fetch/request/<property>/` (e.g. `request/cache/`, `request/credentials/`), constructor at `request/request/` |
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
- HTML pages: titles are like "`<input>` HTML input element". One page holds all of an
  element's attributes, so a question about one attribute lands inside a long page:
  read on from the hit, or grep for "- `name`".
- A plain question about a form field may land on a Learn lesson, the element page or
  the Web API page. The element page has the exact rule.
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
