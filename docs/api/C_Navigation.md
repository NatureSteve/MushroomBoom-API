# C_Navigation

- **Present in:** Forever, Retail
- **Namespace:** `C_Navigation` (functions are called as `C_Navigation.Name(...)`)
- **Blizzard system name(s):** InGameNavigation
- **Source file(s):** `InGameNavigationDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetDistance](#c_navigationgetdistance) | ✓ | ✓ | · | · | · |
| [GetFrame](#c_navigationgetframe) | ✓ | ✓ | · | · | · |
| [GetNearestPartyMemberToken](#c_navigationgetnearestpartymembertoken) | ✓ | ✓ | · | · | · |
| [GetNextWaypointForMap](#c_navigationgetnextwaypointformap) | ✓ | ✓ | · | · | · |
| [GetTargetState](#c_navigationgettargetstate) | ✓ | ✓ | · | · | · |
| [HasValidScreenPosition](#c_navigationhasvalidscreenposition) | ✓ | ✓ | · | · | · |
| [WasClampedToScreen](#c_navigationwasclampedtoscreen) | ✓ | ✓ | · | · | · |

### C_Navigation.GetDistance

**Versions:** Forever, Retail `[FR---]`

```lua
distance = C_Navigation.GetDistance()
```

| Return | Type | Notes |
|---|---|---|
| `distance` | `number` |  |

Flags: `RequiresPlayerPositionAccess`

### C_Navigation.GetFrame

**Versions:** Forever, Retail `[FR---]`

```lua
frame = C_Navigation.GetFrame()
```

| Return | Type | Notes |
|---|---|---|
| `frame` | `ScriptRegion?` |  |

### C_Navigation.GetNearestPartyMemberToken

**Versions:** Forever, Retail `[FR---]`

```lua
unitToken = C_Navigation.GetNearestPartyMemberToken()
```

| Return | Type | Notes |
|---|---|---|
| `unitToken` | `cstring` |  |

Flags: `HasRestrictions`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Navigation.GetNextWaypointForMap

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
state = C_Navigation.GetTargetState()
```

| Return | Type | Notes |
|---|---|---|
| `state` | [`NavigationState`](#navigationstate) |  |

### C_Navigation.HasValidScreenPosition

**Versions:** Forever, Retail `[FR---]`

```lua
hasValidScreenPosition = C_Navigation.HasValidScreenPosition()
```

| Return | Type | Notes |
|---|---|---|
| `hasValidScreenPosition` | `bool` |  |

### C_Navigation.WasClampedToScreen

**Versions:** Forever, Retail `[FR---]`

```lua
wasClamped = C_Navigation.WasClampedToScreen()
```

| Return | Type | Notes |
|---|---|---|
| `wasClamped` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [NAVIGATION_DESTINATION_REACHED](#navigation_destination_reached) | ✓ | ✓ | · | · | · |
| [NAVIGATION_FRAME_CREATED](#navigation_frame_created) | ✓ | ✓ | · | · | · |
| [NAVIGATION_FRAME_DESTROYED](#navigation_frame_destroyed) | ✓ | ✓ | · | · | · |

### NAVIGATION_DESTINATION_REACHED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `isWaypoint` | `bool` |  |

Flags: `SynchronousEvent`

### NAVIGATION_FRAME_CREATED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `region` | `ScriptRegion` |  |

Flags: `SynchronousEvent`

### NAVIGATION_FRAME_DESTROYED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### NavigationState

Lua: `Enum.NavigationState`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Invalid` | 0 |
| `Occluded` | 1 |
| `InRange` | 2 |
| `Disabled` | 3 |
