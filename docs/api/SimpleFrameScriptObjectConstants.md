# SimpleFrameScriptObjectConstants

- **Present in:** Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** SimpleFrameScriptObjectConstants
- **Source file(s):** `SimpleFrameScriptObjectConstantsDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### OnUpdateMode

Lua: `Enum.OnUpdateMode`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `Disabled` | 0 |
| `RunWhenVisible` | 1 |
| `RunWhenVisibleOnce` | 2 |
| `RunOnce` | 3 |
| `RunAlways` | 4 |

### ScriptBindingType

Lua: `Enum.ScriptBindingType`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `Postcall` | 2 |
| `Precall` | 0 |
| `Extrinsic` | 1 |

### ScriptObjectAccessRestriction

Lua: `Enum.ScriptObjectAccessRestriction`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `DenyTaintedAccessWhenAurasAreSecret` | 1 |

### ScriptObjectMetatable

Lua: `Enum.ScriptObjectMetatable`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `Public` | 0 |
| `Forbidden` | 1 |

### ScriptObjectPartition

Lua: `Enum.ScriptObjectPartition`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `Public` | 0 |
| `Forbidden` | 1 |

### ScriptObjectPropagationPath

Lua: `Enum.ScriptObjectPropagationPath`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `Hierarchy` | 0 |
| `Layout` | 1 |

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|
| `RequiresAssignableScript` | Precondition | Error | ✓ | · | · | · |
| `RequiresSupportedScript` | Precondition | ReturnNothing | ✓ | · | · | · |
