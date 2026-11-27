# Totem

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Totem
- **Source file(s):** `TotemDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [DestroyTotem](#destroytotem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumTotemSlots](#getnumtotemslots) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTotemCannotDismiss](#gettotemcannotdismiss) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTotemDuration](#gettotemduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTotemInfo](#gettoteminfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTotemTimeLeft](#gettotemtimeleft) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TargetTotem](#targettotem) | ✓ | ✓ | ✓ | ✓ | ✓ |

### DestroyTotem

**Versions:** all flavors `[FRETM]`

```lua
DestroyTotem(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetNumTotemSlots

**Versions:** all flavors `[FRETM]`

```lua
numSlots = GetNumTotemSlots()
```

| Return | Type | Notes |
|---|---|---|
| `numSlots` | `number` |  |

### GetTotemCannotDismiss

**Versions:** all flavors `[FRETM]`

```lua
cannotDismiss = GetTotemCannotDismiss(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `cannotDismiss` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetTotemDuration

**Versions:** all flavors `[FRETM]`

```lua
duration = GetTotemDuration(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetTotemInfo

**Versions:** all flavors `[FRETM]`

```lua
haveTotem, totemName, startTime, duration, icon, modRate, spellID = GetTotemInfo(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `haveTotem` | `bool` |  |
| `totemName` | `cstring` |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `icon` | `fileID` |  |
| `modRate` | `number` |  |
| `spellID` | `number` |  |

Flags: `MayReturnNothing`, `SecretWhenTotemSlotSecret`, `SecretArguments=AllowedWhenUntainted`

### GetTotemTimeLeft

**Versions:** all flavors `[FRETM]`

```lua
timeLeft = GetTotemTimeLeft(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `timeLeft` | `number?` |  |

Flags: `SecretWhenTotemSlotSecret`, `SecretArguments=AllowedWhenUntainted`

### TargetTotem

**Versions:** all flavors `[FRETM]`

```lua
TargetTotem(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### TotemInfoScript

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `haveTotem` | `bool` |  |
| `totemName` | `cstring` |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `icon` | `fileID` |  |
| `modRate` | `number` |  |
| `spellID` | `number` |  |
