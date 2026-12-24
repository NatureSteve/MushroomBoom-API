# URL

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** URL
- **Source file(s):** `URLDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [LaunchURL](#launchurl) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LoadURLIndex](#loadurlindex) | ✓ | ✓ | · | · | · |

### LaunchURL

**Versions:** all flavors `[FRETM]`

```lua
LaunchURL(url)
```

| Argument | Type | Notes |
|---|---|---|
| `url` | `cstring` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### LoadURLIndex

**Versions:** Forever, Retail `[FR---]`

```lua
LoadURLIndex(index, param?)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |
| `param` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
