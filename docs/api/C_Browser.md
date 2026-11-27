# C_Browser

- **Present in:** all flavors
- **Namespace:** `C_Browser` (functions are called as `C_Browser.Name(...)`)
- **Blizzard system name(s):** Browser
- **Source file(s):** `BrowserDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CloseFullscreenBrowser](#c_browserclosefullscreenbrowser) | ✓ | ✓ | · | · | · |

### C_Browser.CloseFullscreenBrowser

**Versions:** Forever, Retail `[FR---]`

```lua
C_Browser.CloseFullscreenBrowser()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [FULLSCREEN_BROWSER_SPINNER_HIDE](#fullscreen_browser_spinner_hide) | ✓ | ✓ | · | · | · |
| [FULLSCREEN_BROWSER_SPINNER_SHOW](#fullscreen_browser_spinner_show) | ✓ | ✓ | · | · | · |
| [SIMPLE_BROWSER_POPUP](#simple_browser_popup) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SIMPLE_BROWSER_SOCIAL_CALLBACK_INVOKED](#simple_browser_social_callback_invoked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SIMPLE_BROWSER_WEB_ERROR](#simple_browser_web_error) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SIMPLE_BROWSER_WEB_PROXY_FAILED](#simple_browser_web_proxy_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SIMPLE_CHECKOUT_CLOSED](#simple_checkout_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### FULLSCREEN_BROWSER_SPINNER_HIDE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### FULLSCREEN_BROWSER_SPINNER_SHOW

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### SIMPLE_BROWSER_POPUP

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `url` | `string` |  |

Flags: `SynchronousEvent`

### SIMPLE_BROWSER_SOCIAL_CALLBACK_INVOKED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `url` | `string` |  |

Flags: `UniqueEvent`

### SIMPLE_BROWSER_WEB_ERROR

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `errorCode` | `number` |  |

Flags: `SynchronousEvent`

### SIMPLE_BROWSER_WEB_PROXY_FAILED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SIMPLE_CHECKOUT_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
