# GameUI

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** GameUI
- **Source file(s):** `GameUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SetInWorldUIVisibility](#setinworlduivisibility) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUIVisibility](#setuivisibility) | ✓ | ✓ | ✓ | ✓ | ✓ |

### SetInWorldUIVisibility

**Versions:** all flavors `[FRETM]`

```lua
SetInWorldUIVisibility(visible)
```

| Argument | Type | Notes |
|---|---|---|
| `visible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUIVisibility

**Versions:** all flavors `[FRETM]`

```lua
SetUIVisibility(visible)
```

| Argument | Type | Notes |
|---|---|---|
| `visible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
