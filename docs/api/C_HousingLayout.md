# C_HousingLayout

- **Present in:** all flavors
- **Namespace:** `C_HousingLayout` (functions are called as `C_HousingLayout.Name(...)`)
- **Blizzard system name(s):** HousingLayoutUI
- **Source file(s):** `HousingLayoutUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AnyRoomsOnFloor](#c_housinglayoutanyroomsonfloor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanSetViewedFloor](#c_housinglayoutcansetviewedfloor) | ✓ | ✓ | ✓ | ✓ | · |
| [CancelActiveLayoutEditing](#c_housinglayoutcancelactivelayoutediting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConfirmStairChoice](#c_housinglayoutconfirmstairchoice) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeselectFloorplan](#c_housinglayoutdeselectfloorplan) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeselectRoomOrDoor](#c_housinglayoutdeselectroomordoor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBaseRoomFloor](#c_housinglayoutgetbaseroomfloor) | ✓ | ✓ | · | · | · |
| [GetHighestOccupiedFloorIndex](#c_housinglayoutgethighestoccupiedfloorindex) | ✓ | ✓ | · | · | · |
| [GetLowestOccupiedFloorIndex](#c_housinglayoutgetlowestoccupiedfloorindex) | ✓ | ✓ | · | · | · |
| [GetNumActiveRooms](#c_housinglayoutgetnumactiverooms) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumFloors](#c_housinglayoutgetnumfloors) | · | · | ✓ | ✓ | ✓ |
| [GetRoomPlacementBudget](#c_housinglayoutgetroomplacementbudget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRoomPlayerIsIn](#c_housinglayoutgetroomplayerisin) | ✓ | ✓ | · | · | · |
| [GetSelectedBlueprintFloorplan](#c_housinglayoutgetselectedblueprintfloorplan) | ✓ | ✓ | · | · | · |
| [GetSelectedDoor](#c_housinglayoutgetselecteddoor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSelectedFloorplan](#c_housinglayoutgetselectedfloorplan) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSelectedRoom](#c_housinglayoutgetselectedroom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSelectedStairwellRoomCount](#c_housinglayoutgetselectedstairwellroomcount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpentPlacementBudget](#c_housinglayoutgetspentplacementbudget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetViewedFloor](#c_housinglayoutgetviewedfloor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasAnySelections](#c_housinglayouthasanyselections) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasRoomPlacementBudget](#c_housinglayouthasroomplacementbudget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasSelectedBlueprintFloorplan](#c_housinglayouthasselectedblueprintfloorplan) | ✓ | ✓ | · | · | · |
| [HasSelectedDoor](#c_housinglayouthasselecteddoor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasSelectedFloorplan](#c_housinglayouthasselectedfloorplan) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasSelectedRoom](#c_housinglayouthasselectedroom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasStairs](#c_housinglayouthasstairs) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasValidConnection](#c_housinglayouthasvalidconnection) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsBaseRoom](#c_housinglayoutisbaseroom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDraggingRoom](#c_housinglayoutisdraggingroom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDraggingStairwell](#c_housinglayoutisdraggingstairwell) | · | · | · | · | ✓ |
| [MoveDraggedRoom](#c_housinglayoutmovedraggedroom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MoveLayoutCamera](#c_housinglayoutmovelayoutcamera) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveRoom](#c_housinglayoutremoveroom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RoomHasStairs](#c_housinglayoutroomhasstairs) | ✓ | ✓ | · | · | · |
| [RotateFocusedRoom](#c_housinglayoutrotatefocusedroom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RotateRoom](#c_housinglayoutrotateroom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SelectFloorplan](#c_housinglayoutselectfloorplan) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetViewedFloor](#c_housinglayoutsetviewedfloor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StartDrag](#c_housinglayoutstartdrag) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StopDrag](#c_housinglayoutstopdrag) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StopDraggingRoom](#c_housinglayoutstopdraggingroom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ZoomLayoutCamera](#c_housinglayoutzoomlayoutcamera) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_HousingLayout.AnyRoomsOnFloor

**Versions:** all flavors `[FRETM]`

```lua
anyRooms = C_HousingLayout.AnyRoomsOnFloor(floor)
```

| Argument | Type | Notes |
|---|---|---|
| `floor` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `anyRooms` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.CanSetViewedFloor

**Versions:** Forever, Retail, Era, TBC `[FRET-]`

```lua
canSet = C_HousingLayout.CanSetViewedFloor(floor)
```

| Argument | Type | Notes |
|---|---|---|
| `floor` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canSet` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.CancelActiveLayoutEditing

**Versions:** all flavors `[FRETM]`

```lua
C_HousingLayout.CancelActiveLayoutEditing()
```

### C_HousingLayout.ConfirmStairChoice

**Versions:** all flavors `[FRETM]`

```lua
C_HousingLayout.ConfirmStairChoice(choice?)
```

| Argument | Type | Notes |
|---|---|---|
| `choice` | [`HousingLayoutStairDirection?`](HousingLayoutUITypes.md#housinglayoutstairdirection) | If not set, the pending stair operation will be cancelled |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.DeselectFloorplan

**Versions:** all flavors `[FRETM]`

```lua
C_HousingLayout.DeselectFloorplan()
```

### C_HousingLayout.DeselectRoomOrDoor

**Versions:** all flavors `[FRETM]`

```lua
C_HousingLayout.DeselectRoomOrDoor()
```

### C_HousingLayout.GetBaseRoomFloor

**Versions:** Forever, Retail `[FR---]`

```lua
floor = C_HousingLayout.GetBaseRoomFloor()
```

| Return | Type | Notes |
|---|---|---|
| `floor` | `number` |  |

### C_HousingLayout.GetHighestOccupiedFloorIndex

**Versions:** Forever, Retail `[FR---]`

```lua
highestFloorIndex = C_HousingLayout.GetHighestOccupiedFloorIndex()
```

| Return | Type | Notes |
|---|---|---|
| `highestFloorIndex` | `number` |  |

### C_HousingLayout.GetLowestOccupiedFloorIndex

**Versions:** Forever, Retail `[FR---]`

```lua
lowestFloorIndex = C_HousingLayout.GetLowestOccupiedFloorIndex()
```

| Return | Type | Notes |
|---|---|---|
| `lowestFloorIndex` | `number` |  |

### C_HousingLayout.GetNumActiveRooms

**Versions:** all flavors `[FRETM]`

```lua
numRooms = C_HousingLayout.GetNumActiveRooms()
```

| Return | Type | Notes |
|---|---|---|
| `numRooms` | `number` |  |

### C_HousingLayout.GetNumFloors

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
numFloors = C_HousingLayout.GetNumFloors()
```

| Return | Type | Notes |
|---|---|---|
| `numFloors` | `number` |  |

### C_HousingLayout.GetRoomPlacementBudget

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
placementBudget = C_HousingLayout.GetRoomPlacementBudget()
```

> Returns the max room placement budget for the current owned house's interior; Can be increased via house level

| Return | Type | Notes |
|---|---|---|
| `placementBudget` | `number?` | Will be nil if not in an owned House or Plot |

**Signature in Era, TBC, MoP:**

```lua
placementBudget = C_HousingLayout.GetRoomPlacementBudget()
```

> Returns the max room placement budget for the current house interior; Can be increased via house level

| Return | Type | Notes |
|---|---|---|
| `placementBudget` | `number` |  |

### C_HousingLayout.GetRoomPlayerIsIn

**Versions:** Forever, Retail `[FR---]`

```lua
roomGUID = C_HousingLayout.GetRoomPlayerIsIn()
```

> Returns the guid of the interior room the player is standing in, or nil if not currently standing in one

| Return | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |

Flags: `MayReturnNothing`

### C_HousingLayout.GetSelectedBlueprintFloorplan

**Versions:** Forever, Retail `[FR---]`

```lua
roomID, shareCode = C_HousingLayout.GetSelectedBlueprintFloorplan()
```

| Return | Type | Notes |
|---|---|---|
| `roomID` | `number` |  |
| `shareCode` | `cstring` |  |

Flags: `MayReturnNothing`

### C_HousingLayout.GetSelectedDoor

**Versions:** all flavors `[FRETM]`

```lua
selectedDoorComponentID, roomGUID = C_HousingLayout.GetSelectedDoor()
```

> If a door is selected, returns its component id and the guid of the room it belongs to; Otherwise returns nothing

| Return | Type | Notes |
|---|---|---|
| `selectedDoorComponentID` | `number` |  |
| `roomGUID` | `WOWGUID` |  |

Flags: `MayReturnNothing`

### C_HousingLayout.GetSelectedFloorplan

**Versions:** all flavors `[FRETM]`

```lua
roomID = C_HousingLayout.GetSelectedFloorplan()
```

| Return | Type | Notes |
|---|---|---|
| `roomID` | `number?` |  |

### C_HousingLayout.GetSelectedRoom

**Versions:** all flavors `[FRETM]`

```lua
roomGUID = C_HousingLayout.GetSelectedRoom()
```

> If a Room is selected, returns the room's guid; Otherwise returns nothing

| Return | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |

Flags: `MayReturnNothing`

### C_HousingLayout.GetSelectedStairwellRoomCount

**Versions:** all flavors `[FRETM]`

```lua
stairwellRoomCount = C_HousingLayout.GetSelectedStairwellRoomCount()
```

| Return | Type | Notes |
|---|---|---|
| `stairwellRoomCount` | `number` |  |

### C_HousingLayout.GetSpentPlacementBudget

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
spentPlacementBudget = C_HousingLayout.GetSpentPlacementBudget()
```

> Returns how much of the current owned house's room placement budget has been spent; Different kinds of rooms take up different budget amounts, so this value isn't an individual room count, see GetNumActiveRooms for that

| Return | Type | Notes |
|---|---|---|
| `spentPlacementBudget` | `number?` | Will be nil if not in an owned House |

**Signature in Era, TBC, MoP:**

```lua
spentPlacementBudget = C_HousingLayout.GetSpentPlacementBudget()
```

> Returns how much of the current house's room placement budget has been spent; Different kinds of rooms take up different budget amounts, so this value isn't an individual room count, see GetNumActiveRooms for that

| Return | Type | Notes |
|---|---|---|
| `spentPlacementBudget` | `number` |  |

### C_HousingLayout.GetViewedFloor

**Versions:** all flavors `[FRETM]`

```lua
floor = C_HousingLayout.GetViewedFloor()
```

| Return | Type | Notes |
|---|---|---|
| `floor` | `number` |  |

### C_HousingLayout.HasAnySelections

**Versions:** all flavors `[FRETM]`

```lua
hasAnySelections = C_HousingLayout.HasAnySelections()
```

> Returns true if any room, door, or floorplan is currently selected or being dragged

| Return | Type | Notes |
|---|---|---|
| `hasAnySelections` | `bool` |  |

### C_HousingLayout.HasRoomPlacementBudget

**Versions:** all flavors `[FRETM]`

```lua
hasBudget = C_HousingLayout.HasRoomPlacementBudget()
```

> Returns whether there's a max room placement budget available and active for the current player, in the current house's interior

| Return | Type | Notes |
|---|---|---|
| `hasBudget` | `bool` |  |

### C_HousingLayout.HasSelectedBlueprintFloorplan

**Versions:** Forever, Retail `[FR---]`

```lua
hasSelectedBlueprintFloorplan = C_HousingLayout.HasSelectedBlueprintFloorplan()
```

| Return | Type | Notes |
|---|---|---|
| `hasSelectedBlueprintFloorplan` | `bool` |  |

### C_HousingLayout.HasSelectedDoor

**Versions:** all flavors `[FRETM]`

```lua
hasSelectedDoor = C_HousingLayout.HasSelectedDoor()
```

> Returns true if a door component is currently selected

| Return | Type | Notes |
|---|---|---|
| `hasSelectedDoor` | `bool` |  |

### C_HousingLayout.HasSelectedFloorplan

**Versions:** all flavors `[FRETM]`

```lua
hasSelectedFloorplan = C_HousingLayout.HasSelectedFloorplan()
```

| Return | Type | Notes |
|---|---|---|
| `hasSelectedFloorplan` | `bool` |  |

### C_HousingLayout.HasSelectedRoom

**Versions:** all flavors `[FRETM]`

```lua
hasSelectedRoom = C_HousingLayout.HasSelectedRoom()
```

> Returns true if a room is selected, will NOT return true if a door is selected

| Return | Type | Notes |
|---|---|---|
| `hasSelectedRoom` | `bool` |  |

### C_HousingLayout.HasStairs

**Versions:** all flavors `[FRETM]`

```lua
hasStairs = C_HousingLayout.HasStairs(roomRecordID)
```

| Argument | Type | Notes |
|---|---|---|
| `roomRecordID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasStairs` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.HasValidConnection

**Versions:** all flavors `[FRETM]`

```lua
canPlace = C_HousingLayout.HasValidConnection(roomGUID, componentID, roomId)
```

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `componentID` | `number` |  |
| `roomId` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canPlace` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.IsBaseRoom

**Versions:** all flavors `[FRETM]`

```lua
isBaseRoom = C_HousingLayout.IsBaseRoom(roomGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `isBaseRoom` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.IsDraggingRoom

**Versions:** all flavors `[FRETM]`

```lua
isDragging, isAccessibleDrag = C_HousingLayout.IsDraggingRoom()
```

| Return | Type | Notes |
|---|---|---|
| `isDragging` | `bool` |  |
| `isAccessibleDrag` | `bool` |  |

### C_HousingLayout.IsDraggingStairwell

**Versions:** MoP `[----M]`

```lua
isDraggingStairwell = C_HousingLayout.IsDraggingStairwell()
```

| Return | Type | Notes |
|---|---|---|
| `isDraggingStairwell` | `bool` |  |

### C_HousingLayout.MoveDraggedRoom

**Versions:** all flavors `[FRETM]`

```lua
C_HousingLayout.MoveDraggedRoom(sourceDoorIndex, destRoom, destDoorIndex)
```

> Attempt to move the room currently being dragged to a specific connection point on a specific other room

| Argument | Type | Notes |
|---|---|---|
| `sourceDoorIndex` | `number` |  |
| `destRoom` | `WOWGUID` |  |
| `destDoorIndex` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.MoveLayoutCamera

**Versions:** all flavors `[FRETM]`

```lua
C_HousingLayout.MoveLayoutCamera(direction, isPressed)
```

| Argument | Type | Notes |
|---|---|---|
| `direction` | [`HousingLayoutCameraDirection`](HousingLayoutUITypes.md#housinglayoutcameradirection) |  |
| `isPressed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.RemoveRoom

**Versions:** all flavors `[FRETM]`

```lua
C_HousingLayout.RemoveRoom(roomGUID)
```

> Attempt to return a previously placed room to the House Chest

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.RoomHasStairs

**Versions:** Forever, Retail `[FR---]`

```lua
hasStairs = C_HousingLayout.RoomHasStairs(roomGUID)
```

> Returns true of the provided roomGUID is a stairwell. Returns false if roomGUID is invalid

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `hasStairs` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.RotateFocusedRoom

**Versions:** all flavors `[FRETM]`

```lua
C_HousingLayout.RotateFocusedRoom(isLeft)
```

> Rotates either the currently dragged or currently selected room, if either exist

| Argument | Type | Notes |
|---|---|---|
| `isLeft` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.RotateRoom

**Versions:** all flavors `[FRETM]`

```lua
C_HousingLayout.RotateRoom(roomGUID, isLeft)
```

> Attempt to rotate an already placed room

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `isLeft` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.SelectFloorplan

**Versions:** all flavors `[FRETM]`

```lua
C_HousingLayout.SelectFloorplan(roomID)
```

| Argument | Type | Notes |
|---|---|---|
| `roomID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.SetViewedFloor

**Versions:** all flavors `[FRETM]`

```lua
C_HousingLayout.SetViewedFloor(floor)
```

| Argument | Type | Notes |
|---|---|---|
| `floor` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.StartDrag

**Versions:** all flavors `[FRETM]`

```lua
C_HousingLayout.StartDrag()
```

### C_HousingLayout.StopDrag

**Versions:** all flavors `[FRETM]`

```lua
C_HousingLayout.StopDrag()
```

### C_HousingLayout.StopDraggingRoom

**Versions:** all flavors `[FRETM]`

```lua
C_HousingLayout.StopDraggingRoom()
```

### C_HousingLayout.ZoomLayoutCamera

**Versions:** all flavors `[FRETM]`

```lua
zoomChanged = C_HousingLayout.ZoomLayoutCamera(zoomIn)
```

| Argument | Type | Notes |
|---|---|---|
| `zoomIn` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `zoomChanged` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [HOUSING_LAYOUT_DOOR_SELECTED](#housing_layout_door_selected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_LAYOUT_DOOR_SELECTION_CHANGED](#housing_layout_door_selection_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_LAYOUT_DRAG_TARGET_CHANGED](#housing_layout_drag_target_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_LAYOUT_FLOORPLAN_SELECTION_CHANGED](#housing_layout_floorplan_selection_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_LAYOUT_NUM_FLOORS_CHANGED](#housing_layout_num_floors_changed) | · | · | ✓ | ✓ | ✓ |
| [HOUSING_LAYOUT_OCCUPIED_FLOOR_RANGE_CHANGED](#housing_layout_occupied_floor_range_changed) | ✓ | ✓ | · | · | · |
| [HOUSING_LAYOUT_PIN_FRAMES_RELEASED](#housing_layout_pin_frames_released) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_LAYOUT_PIN_FRAME_ADDED](#housing_layout_pin_frame_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_LAYOUT_PIN_FRAME_RELEASED](#housing_layout_pin_frame_released) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_LAYOUT_ROOM_COMPONENT_THEME_SET_CHANGED](#housing_layout_room_component_theme_set_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_LAYOUT_ROOM_MOVED](#housing_layout_room_moved) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_LAYOUT_ROOM_MOVE_INVALID](#housing_layout_room_move_invalid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_LAYOUT_ROOM_RECEIVED](#housing_layout_room_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_LAYOUT_ROOM_REMOVED](#housing_layout_room_removed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_LAYOUT_ROOM_RETURNED](#housing_layout_room_returned) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_LAYOUT_ROOM_SELECTION_CHANGED](#housing_layout_room_selection_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_LAYOUT_ROOM_SNAPPED](#housing_layout_room_snapped) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_LAYOUT_VIEWED_FLOOR_CHANGED](#housing_layout_viewed_floor_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SHOW_STAIR_DIRECTION_CONFIRMATION](#show_stair_direction_confirmation) | ✓ | ✓ | ✓ | ✓ | ✓ |

### HOUSING_LAYOUT_DOOR_SELECTED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `componentID` | `number` |  |

> Fired when one of the door nodes of an already placed room has been selected
Flags: `SynchronousEvent`

### HOUSING_LAYOUT_DOOR_SELECTION_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `hasSelection` | `bool` |  |

> Fired when one of the door nodes of an already placed room has been selected or deselected
Flags: `SynchronousEvent`

### HOUSING_LAYOUT_DRAG_TARGET_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isDraggingRoom` | `bool` |  |

> Fired when an already placed room has either started or stopped being dragged
Flags: `SynchronousEvent`

### HOUSING_LAYOUT_FLOORPLAN_SELECTION_CHANGED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `hasSelection` | `bool` |  |
| `roomID` | `number` |  |
| `blueprintShareCode` | `cstring?` |  |

> Fired when a room option in the House Chest has been selected or deselected
Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `hasSelection` | `bool` |  |
| `roomID` | `number` |  |

> Fired when a room option in the House Chest has been selected or deselected
Flags: `SynchronousEvent`

### HOUSING_LAYOUT_NUM_FLOORS_CHANGED

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `prevNumFloors` | `number` |  |
| `numFloors` | `number` |  |

Flags: `SynchronousEvent`

### HOUSING_LAYOUT_OCCUPIED_FLOOR_RANGE_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `lowestFloor` | `number` |  |
| `highestFloor` | `number` |  |

Flags: `SynchronousEvent`

### HOUSING_LAYOUT_PIN_FRAMES_RELEASED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HOUSING_LAYOUT_PIN_FRAME_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `pinFrame` | `HousingLayoutPinFrame` |  |

Flags: `SynchronousEvent`

### HOUSING_LAYOUT_PIN_FRAME_RELEASED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `pinFrame` | `HousingLayoutPinFrame` |  |

Flags: `SynchronousEvent`

### HOUSING_LAYOUT_ROOM_COMPONENT_THEME_SET_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `componentID` | `number` |  |
| `newThemeSet` | `number` |  |
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

### HOUSING_LAYOUT_ROOM_MOVED

**Versions:** all flavors `[FRETM]`

No payload.

> Fired when a previously placed room has been moved to a different position or rotation
Flags: `SynchronousEvent`

### HOUSING_LAYOUT_ROOM_MOVE_INVALID

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HOUSING_LAYOUT_ROOM_RECEIVED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `playAddedSound` | `bool` |  |

> Fired when info for a newly placed room has been recieved while in Layout Mode
Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `prevNumFloors` | `number` |  |
| `currNumFloors` | `number` |  |
| `isUpstairs` | `bool` |  |

> Fired when info for a newly placed room has been recieved while in Layout Mode
Flags: `SynchronousEvent`

### HOUSING_LAYOUT_ROOM_REMOVED

**Versions:** all flavors `[FRETM]`

No payload.

> Fired when a previously placed room has been removed while in Layout Mode
Flags: `SynchronousEvent`

### HOUSING_LAYOUT_ROOM_RETURNED

**Versions:** all flavors `[FRETM]`

No payload.

> Fired when a room that was being dragged is let go of without being placed, and is returned to the House Chest
Flags: `SynchronousEvent`

### HOUSING_LAYOUT_ROOM_SELECTION_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `hasSelection` | `bool` |  |

> Fired when an already placed room has been selected or deselected
Flags: `SynchronousEvent`

### HOUSING_LAYOUT_ROOM_SNAPPED

**Versions:** all flavors `[FRETM]`

No payload.

> Fired when a room being dragged has been snapped to a particular door connection
Flags: `SynchronousEvent`

### HOUSING_LAYOUT_VIEWED_FLOOR_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `floor` | `number` |  |

Flags: `SynchronousEvent`

### SHOW_STAIR_DIRECTION_CONFIRMATION

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
