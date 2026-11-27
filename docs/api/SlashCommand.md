# SlashCommand

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** SlashCommand
- **Source file(s):** `SlashCommandDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AreDangerousScriptsAllowed](#aredangerousscriptsallowed) | ✓ | ✓ | ✓ | ✓ |
| [SetAllowDangerousScripts](#setallowdangerousscripts) | ✓ | ✓ | ✓ | ✓ |

### AreDangerousScriptsAllowed

**Versions:** all flavors `[RETM]`

```lua
allowed = AreDangerousScriptsAllowed()
```

| Return | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

### SetAllowDangerousScripts

**Versions:** all flavors `[RETM]`

```lua
SetAllowDangerousScripts(allowed)
```

| Argument | Type | Notes |
|---|---|---|
| `allowed` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`
