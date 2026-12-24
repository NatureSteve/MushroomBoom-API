# RaidMarkers

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** RaidMarkers
- **Source file(s):** `RaidMarkersDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanBeRaidTarget](#canberaidtarget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearRaidMarker](#clearraidmarker) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNextAvailableRaidTargetMarkerIndex](#getnextavailableraidtargetmarkerindex) | ✓ | ✓ | · | · | · |
| [GetRaidTargetIndex](#getraidtargetindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRaidMarkerActive](#israidmarkeractive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRaidMarkerSystemEnabled](#israidmarkersystemenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlaceRaidMarker](#placeraidmarker) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveRaidTargets](#removeraidtargets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRaidTarget](#setraidtarget) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CanBeRaidTarget

**Versions:** all flavors `[FRETM]`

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

**Versions:** all flavors `[FRETM]`

```lua
ClearRaidMarker(raidMarkerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `raidMarkerIndex` | `luaIndex` | default `MAX_RAID_MARKERS` |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### GetNextAvailableRaidTargetMarkerIndex

**Versions:** Forever, Retail `[FR---]`

```lua
nextAvailableRaidTargetMarkerIndex = GetNextAvailableRaidTargetMarkerIndex(startIndex, reverseSearch, wrapSearch, treatDeadNonFriendlyAsAvailable)
```

| Argument | Type | Notes |
|---|---|---|
| `startIndex` | `luaIndex` |  |
| `reverseSearch` | `bool` | default `False` |
| `wrapSearch` | `bool` | default `False` |
| `treatDeadNonFriendlyAsAvailable` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `nextAvailableRaidTargetMarkerIndex` | `luaIndex` |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### GetRaidTargetIndex

**Versions:** all flavors `[FRETM]`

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

**Versions:** all flavors `[FRETM]`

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

**Versions:** all flavors `[FRETM]`

```lua
enabled = IsRaidMarkerSystemEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### PlaceRaidMarker

**Versions:** all flavors `[FRETM]`

```lua
PlaceRaidMarker(index, token?)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `token` | `cstring?` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### RemoveRaidTargets

**Versions:** all flavors `[FRETM]`

```lua
RemoveRaidTargets()
```

> Removes all assigned raid target markers.

Flags: `HasRestrictions`

### SetRaidTarget

**Versions:** all flavors `[FRETM]`

```lua
SetRaidTarget(target, userIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `target` | `UnitToken` |  |
| `userIndex` | `luaIndex` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**
