# C_Roleset

- **Present in:** Forever, Retail
- **Namespace:** `C_Roleset` (functions are called as `C_Roleset.Name(...)`)
- **Blizzard system name(s):** RolesetSystem
- **Source file(s):** `RolesetSystemDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ApplyRolesetFilters](#c_rolesetapplyrolesetfilters) | ✓ | ✓ | · | · | · |
| [GetActiveAllowedRolesets](#c_rolesetgetactiveallowedrolesets) | ✓ | ✓ | · | · | · |
| [GetActiveBlockedRolesets](#c_rolesetgetactiveblockedrolesets) | ✓ | ✓ | · | · | · |

### C_Roleset.ApplyRolesetFilters

**Versions:** Forever, Retail `[FR---]`

```lua
C_Roleset.ApplyRolesetFilters(blockedRolesets, allowedRolesets)
```

> Sets or clears both blocklist and allowlist filters atomically with a single visibility reevaluation. Pass an empty table to clear the corresponding filter. Blocked for tainted callers while in combat lockdown.

| Argument | Type | Notes |
|---|---|---|
| `blockedRolesets` | `string[]` |  |
| `allowedRolesets` | `string[]` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Roleset.GetActiveAllowedRolesets

**Versions:** Forever, Retail `[FR---]`

```lua
allowedRolesets = C_Roleset.GetActiveAllowedRolesets()
```

> Returns the rolesets in the currently active allowlist.

| Return | Type | Notes |
|---|---|---|
| `allowedRolesets` | `string[]` |  |

### C_Roleset.GetActiveBlockedRolesets

**Versions:** Forever, Retail `[FR---]`

```lua
blockedRolesets = C_Roleset.GetActiveBlockedRolesets()
```

> Returns the rolesets in the currently active blocklist.

| Return | Type | Notes |
|---|---|---|
| `blockedRolesets` | `string[]` |  |
