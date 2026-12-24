# Os

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Os
- **Source file(s):** `OsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CopyToClipboard](#copytoclipboard) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTimePreciseSec](#gettimeprecisesec) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CopyToClipboard

**Versions:** all flavors `[FRETM]`

```lua
length = CopyToClipboard(text, removeMarkup)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `removeMarkup` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `length` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### GetTimePreciseSec

**Versions:** all flavors `[FRETM]`

```lua
time = GetTimePreciseSec()
```

| Return | Type | Notes |
|---|---|---|
| `time` | `number` |  |
