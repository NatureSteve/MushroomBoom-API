# SoulbindsConstants

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** SoulbindsConstants
- **Source file(s):** `SoulbindsConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### AddSoulbindConduitReason

Lua: `Enum.AddSoulbindConduitReason`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Cheat` | 1 |
| `SpellEffect` | 2 |
| `Upgrade` | 3 |

### SoulbindConduitFlags

Lua: `Enum.SoulbindConduitFlags`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `VisibleToGetallsoulbindconduitScript` | 1 |

### SoulbindConduitInstallResult

Lua: `Enum.SoulbindConduitInstallResult`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `InvalidItem` | 1 |
| `InvalidConduit` | 2 |
| `InvalidTalent` | 3 |
| `DuplicateConduit` | 4 |
| `ForgeNotInProximity` | 5 |
| `SocketNotEmpty` | 6 |

### SoulbindConduitTransactionType

Lua: `Enum.SoulbindConduitTransactionType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Install` | 0 |
| `Uninstall` | 1 |

### SoulbindConduitType

Lua: `Enum.SoulbindConduitType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Finesse` | 0 |
| `Potency` | 1 |
| `Endurance` | 2 |
| `Flex` | 3 |

### SoulbindNodeState

Lua: `Enum.SoulbindNodeState`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Unavailable` | 0 |
| `Unselected` | 1 |
| `Selectable` | 2 |
| `Selected` | 3 |
