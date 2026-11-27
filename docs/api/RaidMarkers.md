# RaidMarkers

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** RaidMarkers
- **Source file(s):** `RaidMarkersDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CanBeRaidTarget](#canberaidtarget) | ✓ | ✓ | ✓ | ✓ |
| [ClearRaidMarker](#clearraidmarker) | ✓ | ✓ | ✓ | ✓ |
| [GetRaidTargetIndex](#getraidtargetindex) | ✓ | ✓ | ✓ | ✓ |
| [IsRaidMarkerActive](#israidmarkeractive) | ✓ | ✓ | ✓ | ✓ |
| [IsRaidMarkerSystemEnabled](#israidmarkersystemenabled) | ✓ | ✓ | ✓ | ✓ |
| [PlaceRaidMarker](#placeraidmarker) | ✓ | ✓ | ✓ | ✓ |
| [RemoveRaidTargets](#removeraidtargets) | ✓ | ✓ | ✓ | ✓ |
| [SetRaidTarget](#setraidtarget) | ✓ | ✓ | ✓ | ✓ |

### CanBeRaidTarget

**Versions:** all flavors `[RETM]`

```lua
result = CanBeRaidTarget(target)
```

| Argument | Type | Notes |
|---|---|---|
| `target` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ClearRaidMarker

**Versions:** all flavors `[RETM]`

```lua
ClearRaidMarker(raidMarkerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `raidMarkerIndex` | `luaIndex` | default `MAX_RAID_MARKERS` |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### GetRaidTargetIndex

**Versions:** all flavors `[RETM]`

```lua
result = GetRaidTargetIndex(target)
```

| Argument | Type | Notes |
|---|---|---|
| `target` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `luaIndex?` |  |

Flags: `SecretReturns`, `SecretArguments=AllowedWhenUntainted`

### IsRaidMarkerActive

**Versions:** all flavors `[RETM]`

```lua
result = IsRaidMarkerActive(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### IsRaidMarkerSystemEnabled

**Versions:** all flavors `[RETM]`

```lua
enabled = IsRaidMarkerSystemEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### PlaceRaidMarker

**Versions:** all flavors `[RETM]`

```lua
PlaceRaidMarker(index, token?)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `token` | `cstring?` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### RemoveRaidTargets

**Versions:** all flavors `[RETM]`

```lua
RemoveRaidTargets()
```

> Removes all assigned raid target markers.

Flags: `HasRestrictions`

### SetRaidTarget

**Versions:** all flavors `[RETM]`

```lua
SetRaidTarget(target, userIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `target` | `UnitToken` |  |
| `userIndex` | `luaIndex` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`
