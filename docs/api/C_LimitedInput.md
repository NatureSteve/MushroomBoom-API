# C_LimitedInput

- **Present in:** all flavors
- **Namespace:** `C_LimitedInput` (functions are called as `C_LimitedInput.Name(...)`)
- **Blizzard system name(s):** LimitedInput
- **Source file(s):** `LimitedInputDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [LimitedInputAllowed](#c_limitedinputlimitedinputallowed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_LimitedInput.LimitedInputAllowed

**Versions:** all flavors `[FRETM]`

```lua
allowed = C_LimitedInput.LimitedInputAllowed(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`LimitedInputType`](#limitedinputtype) |  |

| Return | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### LimitedInputType

Lua: `Enum.LimitedInputType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `MouseMove` | 0 |
| `MouseDown` | 1 |
| `MouseUp` | 2 |
| `MouseWheel` | 3 |
