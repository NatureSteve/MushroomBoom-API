# C_Navigation

- **Present in:** Retail
- **Namespace:** `C_Navigation` (functions are called as `C_Navigation.Name(...)`)
- **Blizzard system name(s):** InGameNavigation
- **Source file(s):** `InGameNavigationDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetDistance](#c_navigationgetdistance) | ✓ | · | · | · |
| [GetFrame](#c_navigationgetframe) | ✓ | · | · | · |
| [GetNearestPartyMemberToken](#c_navigationgetnearestpartymembertoken) | ✓ | · | · | · |
| [GetNextWaypointForMap](#c_navigationgetnextwaypointformap) | ✓ | · | · | · |
| [GetTargetState](#c_navigationgettargetstate) | ✓ | · | · | · |
| [HasValidScreenPosition](#c_navigationhasvalidscreenposition) | ✓ | · | · | · |
| [WasClampedToScreen](#c_navigationwasclampedtoscreen) | ✓ | · | · | · |

### C_Navigation.GetDistance

**Versions:** Retail `[R---]`

```lua
distance = C_Navigation.GetDistance()
```

| Return | Type | Notes |
|---|---|---|
| `distance` | `number` |  |

### C_Navigation.GetFrame

**Versions:** Retail `[R---]`

```lua
frame = C_Navigation.GetFrame()
```

| Return | Type | Notes |
|---|---|---|
| `frame` | `ScriptRegion?` |  |

### C_Navigation.GetNearestPartyMemberToken

**Versions:** Retail `[R---]`

```lua
unitToken = C_Navigation.GetNearestPartyMemberToken()
```

| Return | Type | Notes |
|---|---|---|
| `unitToken` | `cstring` |  |

Flags: `HasRestrictions`

### C_Navigation.GetNextWaypointForMap

**Versions:** Retail `[R---]`

```lua
x, y, waypointDescription = C_Navigation.GetNextWaypointForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |
| `waypointDescription` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Navigation.GetTargetState

**Versions:** Retail `[R---]`

```lua
state = C_Navigation.GetTargetState()
```

| Return | Type | Notes |
|---|---|---|
| `state` | [`NavigationState`](#navigationstate) |  |

### C_Navigation.HasValidScreenPosition

**Versions:** Retail `[R---]`

```lua
hasValidScreenPosition = C_Navigation.HasValidScreenPosition()
```

| Return | Type | Notes |
|---|---|---|
| `hasValidScreenPosition` | `bool` |  |

### C_Navigation.WasClampedToScreen

**Versions:** Retail `[R---]`

```lua
wasClamped = C_Navigation.WasClampedToScreen()
```

| Return | Type | Notes |
|---|---|---|
| `wasClamped` | `bool` |  |

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [NAVIGATION_DESTINATION_REACHED](#navigation_destination_reached) | ✓ | · | · | · |
| [NAVIGATION_FRAME_CREATED](#navigation_frame_created) | ✓ | · | · | · |
| [NAVIGATION_FRAME_DESTROYED](#navigation_frame_destroyed) | ✓ | · | · | · |

### NAVIGATION_DESTINATION_REACHED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `isWaypoint` | `bool` |  |

Flags: `SynchronousEvent`

### NAVIGATION_FRAME_CREATED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `region` | `ScriptRegion` |  |

Flags: `SynchronousEvent`

### NAVIGATION_FRAME_DESTROYED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### NavigationState

Lua: `Enum.NavigationState`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `Invalid` | 0 |
| `Occluded` | 1 |
| `InRange` | 2 |
| `Disabled` | 3 |
