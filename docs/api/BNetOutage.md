# BNetOutage

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** BNetOutage
- **Source file(s):** `BNetOutageDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ClearOutage](#clearoutage) | ✓ | ✓ | ✓ | ✓ |
| [OutageDetected](#outagedetected) | ✓ | ✓ | ✓ | ✓ |

### ClearOutage

**Versions:** all flavors `[RETM]`

```lua
ClearOutage()
```

Flags: `HasRestrictions`

### OutageDetected

**Versions:** all flavors `[RETM]`

```lua
OutageDetected()
```

Flags: `HasRestrictions`
