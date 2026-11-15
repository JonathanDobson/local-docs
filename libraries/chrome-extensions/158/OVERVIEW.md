# Chrome Extensions (developer.chrome.com, snapshot at Chrome 158)

Google's official documentation for building Chrome extensions on Manifest V3:
tutorials, concepts (service workers, content scripts, messaging, permissions),
UI surfaces, migration from Manifest V2, the manifest key reference, the
permissions list and the generated `chrome.*` / `browser.*` API reference. The
site is unversioned, so this is a dated snapshot taken 2026-11-15, when Chrome
stable was 158.0.8127.37. Each page was fetched as the site's own Markdown
rendering (`<page URL>.md.txt`) from developer.chrome.com/docs/extensions/.
The legacy Manifest V2 section and the Chrome Web Store docs (/docs/webstore/)
are not included.

## Layout

`content/` mirrors the site's URL paths below `/docs/extensions/`, except that
`reference/` is stored as `api-reference/`. A page with child pages is
`<path>/_index.md`.

| Folder | Holds |
|---|---|
| `get-started/` | Overview and tutorials (`tutorial/hello-world.md`, `debug.md`, `scripts-activetab.md`, `service-worker-events.md`, `popup-tabs-manager.md`) |
| `develop/concepts/` | Core concepts: service workers (`service-workers/`), content scripts, messaging, native messaging, permissions, match patterns, network requests, storage and cookies, `browser` namespace |
| `develop/ui/` | Action, popup, side panel, context menus, options page, omnibox, commands, notifications, icons, i18n, overriding Chrome pages, themes |
| `develop/migrate/` | Manifest V2 to V3 migration guide, checklist, MV2 support timeline, known issues |
| `develop/security-privacy/` | Security and user-privacy guidance |
| `how-to/` | Task guides: DevTools extensions, distribution (Linux hosting, install outside the store), OAuth, GCM/web push, Google Analytics 4, testing (unit, end-to-end, Puppeteer), web platform APIs (WebHID, WebUSB, WebSockets, geolocation, screen capture) |
| `api-reference/api/` | One page per API namespace (`tabs.md`, `runtime.md`, `scripting.md`, `storage/_index.md`, `declarativeNetRequest.md`, `devtools/*`, `enterprise/*`, `system/*` …): description, permissions, manifest keys, types, properties, methods with TypeScript signatures, events |
| `api-reference/manifest/` | `manifest.json` format (`_index.md`) and one page per key (`background.md`, `content-scripts.md`, `content-security-policy.md`, `web-accessible-resources.md` …) |
| `api-reference/permissions-list.md` | Every permission string and the install warning it triggers |
| `release-notes/whats-new.md` | The "What's new in Chrome extensions" log (per-Chrome-version changes, policy and blog notices) |
| `ai/`, `support/`, `samples.md` | Building with AI tools, getting help / filing bugs, index of official samples |

## Where to look for…

| Task | File |
|---|---|
| First extension, loading an unpacked extension | `get-started/tutorial/hello-world.md`, `get-started/tutorial/debug.md` |
| manifest.json structure and every key | `api-reference/manifest/_index.md`, `api-reference/manifest/<key>.md` |
| Which permission to request, install warnings | `develop/concepts/declare-permissions.md`, `api-reference/permissions-list.md`, `develop/concepts/permission-warnings.md`, `develop/concepts/activeTab.md` |
| Background service worker: lifecycle, termination, events | `develop/concepts/service-workers/` (`basics.md`, `lifecycle.md`, `events.md`) |
| Content scripts, isolated vs main world, injection | `develop/concepts/content-scripts.md`, `api-reference/manifest/content-scripts.md`, `api-reference/api/scripting.md` |
| Messaging between scripts, ports, other extensions, native apps | `develop/concepts/messaging.md`, `develop/concepts/native-messaging.md`, `api-reference/manifest/externally-connectable.md` |
| Storing data | `api-reference/api/storage/_index.md`, `develop/concepts/storage-and-cookies.md` |
| Blocking or modifying network requests | `api-reference/api/declarativeNetRequest.md`, `develop/migrate/blocking-web-requests.md`, `api-reference/api/webRequest.md` |
| DOM access from the service worker | `api-reference/api/offscreen.md` |
| Toolbar action, popup, side panel, context menu | `develop/ui/implement-action.md`, `develop/ui/add-popup.md`, `develop/ui/create-a-side-panel.md`, `develop/ui/context-menu.md`, matching `api-reference/api/*.md` |
| Migrating from Manifest V2 | `develop/migrate/_index.md`, `develop/migrate/checklist.md`, `develop/migrate/to-service-workers.md`, `develop/migrate/remote-hosted-code.md` |
| User scripts (userscript managers) | `api-reference/api/userScripts.md` |
| Testing | `how-to/test/unit-testing.md`, `how-to/test/end-to-end-testing.md`, `how-to/test/puppeteer.md` |
| OAuth / Google sign-in | `how-to/integrate/oauth.md`, `api-reference/api/identity.md`, `api-reference/manifest/oauth2.md` |
| Recent platform changes | `release-notes/whats-new.md` |

## Version notes

- **`browser` namespace (Chrome 148):** all extension APIs are also available as
  `browser.*` (`chrome.tabs === browser.tabs`); the API reference now shows
  signatures as `browser.<ns>.<method>()` and marks "browser.* since Chrome 148".
  From Chrome 152 extensions with a DevTools page can use it too. See
  `develop/concepts/browser-namespace.md` (includes advice for
  `webextension-polyfill` users).
- **Manifest V2 is gone:** disabled for everyone from Chrome 138/139 (the
  `ExtensionManifestV2Availability` enterprise policy was removed in 139); all
  remaining MV2 extensions were removed from the Chrome Web Store on
  2026-08-31 (`develop/migrate/mv2-deprecation-timeline.md`).
- Recent entries in `release-notes/whats-new.md`: `browser.publicSuffix` API
  (Chrome 153), `"tab"` context for `contextMenus` (150), 1024-byte alarm name
  limit (150), synchronous `userScripts.execute()` validation (149), promise
  support in DevTools APIs (149), opt-in structured clone message serialization
  (148).
- API pages mark per-member minimum versions (e.g. "Chrome 140+"); check them
  rather than assuming everything here works in older Chrome.

## Search tips

- Pages are named after the API namespace in camelCase (`declarativeNetRequest`,
  `tabGroups`, `sidePanel`, `userScripts`); anchors on the live site are
  `#method-<name>`, `#event-<name>`, `#type-<Name>`.
- Manifest keys use snake_case in JSON (`host_permissions`,
  `web_accessible_resources`, `minimum_chrome_version`, `side_panel`) but
  hyphenated file names (`web-accessible-resources.md`).
- "Extension service worker" is the MV3 background context (manifest key
  `background.service_worker`); it stops after 30 seconds of inactivity.
- Content-script execution worlds are `ISOLATED` (default) and `MAIN`.
- Links inside pages point at developer.chrome.com (sometimes with a `.md.txt`
  suffix); map `/docs/extensions/reference/...` to `api-reference/...` here.
