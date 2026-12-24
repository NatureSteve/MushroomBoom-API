# C_BlizzCon2026

- **Present in:** Forever, Retail
- **Namespace:** `C_BlizzCon2026` (functions are called as `C_BlizzCon2026.Name(...)`)
- **Blizzard system name(s):** BlizzCon2026Scripts
- **Source file(s):** `BlizzCon2026Documentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetExperience](#c_blizzcon2026getexperience) | ✓ | ✓ | · | · | · |
| [IsActive](#c_blizzcon2026isactive) | ✓ | ✓ | · | · | · |
| [IsColdSwapFeatureEnabled](#c_blizzcon2026iscoldswapfeatureenabled) | ✓ | ✓ | · | · | · |
| [SetExperience](#c_blizzcon2026setexperience) | ✓ | ✓ | · | · | · |

### C_BlizzCon2026.GetExperience

**Versions:** Forever, Retail `[FR---]`

```lua
experience = C_BlizzCon2026.GetExperience()
```

| Return | Type | Notes |
|---|---|---|
| `experience` | [`Bc26Experience`](#bc26experience) |  |

### C_BlizzCon2026.IsActive

**Versions:** Forever, Retail `[FR---]`

```lua
isActive = C_BlizzCon2026.IsActive()
```

| Return | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### C_BlizzCon2026.IsColdSwapFeatureEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
isEnabled = C_BlizzCon2026.IsColdSwapFeatureEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_BlizzCon2026.SetExperience

**Versions:** Forever, Retail `[FR---]`

```lua
C_BlizzCon2026.SetExperience(experience)
```

| Argument | Type | Notes |
|---|---|---|
| `experience` | [`Bc26Experience`](#bc26experience) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [BC_26_COLD_SWAP_FEATURE_ENABLED_CHANGED](#bc_26_cold_swap_feature_enabled_changed) | ✓ | ✓ | · | · | · |
| [BC_26_EXPERIENCE_CHANGED](#bc_26_experience_changed) | ✓ | ✓ | · | · | · |

### BC_26_COLD_SWAP_FEATURE_ENABLED_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `newEnabled` | `bool` |  |
| `oldEnabled` | `bool` |  |

Flags: `UniqueEvent`

### BC_26_EXPERIENCE_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `newExperience` | [`Bc26Experience`](#bc26experience) |  |
| `oldExperience` | [`Bc26Experience`](#bc26experience) |  |

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### Bc26Experience

Lua: `Enum.Bc26Experience`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Skyborne` | 0 |
| `Dungeon` | 1 |
