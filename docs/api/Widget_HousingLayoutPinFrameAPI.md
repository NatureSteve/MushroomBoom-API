# HousingLayoutPinFrameAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** HousingLayoutPinFrameAPI
- **Source file(s):** `HousingLayoutPinFrameAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanMove](#objcanmove) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanRemove](#objcanremove) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanRotate](#objcanrotate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Drag](#objdrag) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDoorConnectionInfo](#objgetdoorconnectioninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPinType](#objgetpintype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRoomGUID](#objgetroomguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRoomName](#objgetroomname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAnyPartOfRoomSelected](#objisanypartofroomselected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsConnectedToDraggingRoom](#objisconnectedtodraggingroom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsOccupiedDoor](#objisoccupieddoor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPartOfDraggingRoom](#objispartofdraggingroom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSelected](#objisselected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsValid](#objisvalid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsValidForSelectedFloorplan](#objisvalidforselectedfloorplan) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Select](#objselect) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUpdateCallback](#objsetupdatecallback) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CanMove

**Versions:** all flavors `[FRETM]`

```lua
moveRestriction = obj:CanMove()
```

| Return | Type | Notes |
|---|---|---|
| `moveRestriction` | [`HousingLayoutRestriction`](PlayerHousingConstants.md#housinglayoutrestriction) |  |

### CanRemove

**Versions:** all flavors `[FRETM]`

```lua
removalRestriction = obj:CanRemove()
```

| Return | Type | Notes |
|---|---|---|
| `removalRestriction` | [`HousingLayoutRestriction`](PlayerHousingConstants.md#housinglayoutrestriction) |  |

### CanRotate

**Versions:** all flavors `[FRETM]`

```lua
rotateRestriction = obj:CanRotate()
```

| Return | Type | Notes |
|---|---|---|
| `rotateRestriction` | [`HousingLayoutRestriction`](PlayerHousingConstants.md#housinglayoutrestriction) |  |

### Drag

**Versions:** all flavors `[FRETM]`

```lua
obj:Drag(isAccessible)
```

| Argument | Type | Notes |
|---|---|---|
| `isAccessible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetDoorConnectionInfo

**Versions:** all flavors `[FRETM]`

```lua
connectionInfo = obj:GetDoorConnectionInfo()
```

| Return | Type | Notes |
|---|---|---|
| `connectionInfo` | [`DoorConnectionInfo?`](HousingLayoutUITypes.md#doorconnectioninfo) |  |

### GetPinType

**Versions:** all flavors `[FRETM]`

```lua
type = obj:GetPinType()
```

| Return | Type | Notes |
|---|---|---|
| `type` | [`HousingLayoutPinType`](HousingLayoutUITypes.md#housinglayoutpintype) |  |

### GetRoomGUID

**Versions:** all flavors `[FRETM]`

```lua
roomGUID = obj:GetRoomGUID()
```

| Return | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |

### GetRoomName

**Versions:** all flavors `[FRETM]`

```lua
name = obj:GetRoomName()
```

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring?` |  |

### IsAnyPartOfRoomSelected

**Versions:** all flavors `[FRETM]`

```lua
isSelected = obj:IsAnyPartOfRoomSelected()
```

> Returns true if this pin's associated room, or anything attached to it, is selected. Ex: If pin is for a door, returns true if its room, or any other doors on that room, are selected

| Return | Type | Notes |
|---|---|---|
| `isSelected` | `bool` |  |

### IsConnectedToDraggingRoom

**Versions:** all flavors `[FRETM]`

```lua
isConnectedToDraggingRoom = obj:IsConnectedToDraggingRoom()
```

| Return | Type | Notes |
|---|---|---|
| `isConnectedToDraggingRoom` | `bool` |  |

### IsOccupiedDoor

**Versions:** all flavors `[FRETM]`

```lua
isOccupied = obj:IsOccupiedDoor()
```

> Will be nil if pin is not a Door

| Return | Type | Notes |
|---|---|---|
| `isOccupied` | `bool?` |  |

### IsPartOfDraggingRoom

**Versions:** all flavors `[FRETM]`

```lua
isPartOfDraggingRoom = obj:IsPartOfDraggingRoom()
```

| Return | Type | Notes |
|---|---|---|
| `isPartOfDraggingRoom` | `bool` |  |

### IsSelected

**Versions:** all flavors `[FRETM]`

```lua
isSelected = obj:IsSelected()
```

> Returns true if this pin's object is itself selected; See IsAnyPartOfRoomSelected for a broader Selected check

| Return | Type | Notes |
|---|---|---|
| `isSelected` | `bool` |  |

### IsValid

**Versions:** all flavors `[FRETM]`

```lua
isValid = obj:IsValid()
```

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

### IsValidForSelectedFloorplan

**Versions:** all flavors `[FRETM]`

```lua
isValid = obj:IsValidForSelectedFloorplan()
```

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

### Select

**Versions:** all flavors `[FRETM]`

```lua
obj:Select()
```

### SetUpdateCallback

**Versions:** all flavors `[FRETM]`

```lua
obj:SetUpdateCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`PinUpdatedCallback`](HousingLayoutUITypes.md#pinupdatedcallback) |  |

Flags: `SecretArguments=AllowedWhenUntainted`
