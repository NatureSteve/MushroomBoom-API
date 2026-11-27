# C_HousingBlueprint

- **Present in:** Retail
- **Namespace:** `C_HousingBlueprint` (functions are called as `C_HousingBlueprint.Name(...)`)
- **Blizzard system name(s):** HousingBlueprintUI
- **Source file(s):** `HousingBlueprintUIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CanExportRoom](#c_housingblueprintcanexportroom) | ✓ | · | · | · |
| [CanExportTypeFromCurrentLocation](#c_housingblueprintcanexporttypefromcurrentlocation) | ✓ | · | · | · |
| [CanImportTypeFromCurrentLocation](#c_housingblueprintcanimporttypefromcurrentlocation) | ✓ | · | · | · |
| [DeleteBlueprint](#c_housingblueprintdeleteblueprint) | ✓ | · | · | · |
| [ExportBlueprint](#c_housingblueprintexportblueprint) | ✓ | · | · | · |
| [ExportRoomBlueprint](#c_housingblueprintexportroomblueprint) | ✓ | · | · | · |
| [GetBlueprintHyperlink](#c_housingblueprintgetblueprinthyperlink) | ✓ | · | · | · |
| [GetBlueprintTypeForCode](#c_housingblueprintgetblueprinttypeforcode) | ✓ | · | · | · |
| [GetExportAvailability](#c_housingblueprintgetexportavailability) | ✓ | · | · | · |
| [GetFeatureAvailability](#c_housingblueprintgetfeatureavailability) | ✓ | · | · | · |
| [GetImportAvailability](#c_housingblueprintgetimportavailability) | ✓ | · | · | · |
| [ImportBlueprint](#c_housingblueprintimportblueprint) | ✓ | · | · | · |
| [IsShareCodeValid](#c_housingblueprintissharecodevalid) | ✓ | · | · | · |
| [RenameBlueprint](#c_housingblueprintrenameblueprint) | ✓ | · | · | · |
| [RequestBlueprintCollection](#c_housingblueprintrequestblueprintcollection) | ✓ | · | · | · |
| [RequestBlueprintContents](#c_housingblueprintrequestblueprintcontents) | ✓ | · | · | · |
| [RequestBlueprintContentsForContext](#c_housingblueprintrequestblueprintcontentsforcontext) | ✓ | · | · | · |
| [StartImportRoomBlueprint](#c_housingblueprintstartimportroomblueprint) | ✓ | · | · | · |
| [UpdateBlueprintStringFromInput](#c_housingblueprintupdateblueprintstringfrominput) | ✓ | · | · | · |

### C_HousingBlueprint.CanExportRoom

**Versions:** Retail `[R---]`

```lua
canExport = C_HousingBlueprint.CanExportRoom(roomGUID)
```

> Returns true if the specific room is allowed to be exported

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `canExport` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.CanExportTypeFromCurrentLocation

**Versions:** Retail `[R---]`

```lua
locationValid = C_HousingBlueprint.CanExportTypeFromCurrentLocation(type)
```

> Returns true if the player's current location is a valid place to attempt to export a specific kind of blueprint

| Argument | Type | Notes |
|---|---|---|
| `type` | [`HousingBlueprintType`](PlayerHousingConstants.md#housingblueprinttype) |  |

| Return | Type | Notes |
|---|---|---|
| `locationValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.CanImportTypeFromCurrentLocation

**Versions:** Retail `[R---]`

```lua
locationValid = C_HousingBlueprint.CanImportTypeFromCurrentLocation(type)
```

> Returns true if the player's current location is a valid place to attempt to import a specific kind of blueprint

| Argument | Type | Notes |
|---|---|---|
| `type` | [`HousingBlueprintType`](PlayerHousingConstants.md#housingblueprinttype) |  |

| Return | Type | Notes |
|---|---|---|
| `locationValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.DeleteBlueprint

**Versions:** Retail `[R---]`

```lua
C_HousingBlueprint.DeleteBlueprint(blueprintID)
```

> Delete the specified owned blueprint; Listen for HousingBlueprintDeleteSuccess and HousingBlueprintDeleteFailure for results

| Argument | Type | Notes |
|---|---|---|
| `blueprintID` | `BigUInteger` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.ExportBlueprint

**Versions:** Retail `[R---]`

```lua
C_HousingBlueprint.ExportBlueprint(type, name)
```

> Saves out a new Blueprint of the specified type, using the specified name, if available, based on where the player is currently standing (see GetExportAvailability); Listen for HousingBlueprintExportSuccess and HousingBlueprintExportFailure for results

| Argument | Type | Notes |
|---|---|---|
| `type` | [`HousingBlueprintType`](PlayerHousingConstants.md#housingblueprinttype) |  |
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.ExportRoomBlueprint

**Versions:** Retail `[R---]`

```lua
C_HousingBlueprint.ExportRoomBlueprint(name, roomGUID)
```

> Saves out a new Blueprint of the specified room, using the specified name, if available (see GetExportAvailability); Listen for HousingBlueprintExportSuccess and HousingBlueprintExportFailure for results

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `roomGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.GetBlueprintHyperlink

**Versions:** Retail `[R---]`

```lua
hyperLink = C_HousingBlueprint.GetBlueprintHyperlink(blueprintShareCode)
```

| Argument | Type | Notes |
|---|---|---|
| `blueprintShareCode` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `hyperLink` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.GetBlueprintTypeForCode

**Versions:** Retail `[R---]`

```lua
type = C_HousingBlueprint.GetBlueprintTypeForCode(shareCode)
```

> Returns what type of Blueprint the specified code is for; Will return HousingBlueprintType.None if code is invalid; Does NOT check whether the shareCode actually matches up to a real valid Blueprint

| Argument | Type | Notes |
|---|---|---|
| `shareCode` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `type` | [`HousingBlueprintType`](PlayerHousingConstants.md#housingblueprinttype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.GetExportAvailability

**Versions:** Retail `[R---]`

```lua
availability = C_HousingBlueprint.GetExportAvailability()
```

> Returns success if the player can currently export Blueprints, or a specific error type (ex: invalid location or permissions)

| Return | Type | Notes |
|---|---|---|
| `availability` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

### C_HousingBlueprint.GetFeatureAvailability

**Versions:** Retail `[R---]`

```lua
blueprintsAvailability = C_HousingBlueprint.GetFeatureAvailability()
```

> Returns success if Blueprints as a feature is currently enabled and available

| Return | Type | Notes |
|---|---|---|
| `blueprintsAvailability` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

### C_HousingBlueprint.GetImportAvailability

**Versions:** Retail `[R---]`

```lua
availability = C_HousingBlueprint.GetImportAvailability()
```

> Returns success if the player can currently import Blueprints, or a specific error type (ex: invalid location or permissions)

| Return | Type | Notes |
|---|---|---|
| `availability` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

### C_HousingBlueprint.ImportBlueprint

**Versions:** Retail `[R---]`

```lua
C_HousingBlueprint.ImportBlueprint(shareCode)
```

> Imports the specified blueprint, if available (see GetImportAvailability and CanImportTypeFromCurrentLocation); Listen for HousingBlueprintImportSuccess and HousingBlueprintImportFailure for results

| Argument | Type | Notes |
|---|---|---|
| `shareCode` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.IsShareCodeValid

**Versions:** Retail `[R---]`

```lua
isValid = C_HousingBlueprint.IsShareCodeValid(shareCode)
```

> Returns true if the string matches the valid expected format for a Blueprint Share Code; Does NOT check whether the shareCode actually matches up to a real valid Blueprint

| Argument | Type | Notes |
|---|---|---|
| `shareCode` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.RenameBlueprint

**Versions:** Retail `[R---]`

```lua
C_HousingBlueprint.RenameBlueprint(blueprintID, newName)
```

> Rename the specified owned blueprint to the specified name; Listen for HousingBlueprintRenameSuccess and HousingBlueprintRenameFailure for results

| Argument | Type | Notes |
|---|---|---|
| `blueprintID` | `BigUInteger` |  |
| `newName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.RequestBlueprintCollection

**Versions:** Retail `[R---]`

```lua
C_HousingBlueprint.RequestBlueprintCollection()
```

> Request the full list of all of the player's Blueprints; This is async, either the HOUSING_BLUEPRINT_COLLECTION_RECEIVED or HOUSING_BLUEPRINT_COLLECTION_FAILURE event will eventually be fired as a result

### C_HousingBlueprint.RequestBlueprintContents

**Versions:** Retail `[R---]`

```lua
C_HousingBlueprint.RequestBlueprintContents(shareCode)
```

> Request the full contents of a specific Blueprint, in context of the current owned plot or house (if any); This is async as content info includes dynamic data from the server, either the HOUSING_BLUEPRINT_CONTENTS_RECEIVED or HOUSING_BLUEPRINT_CONTENTS_FAILURE event will eventually be fired as a result; Calling this again before a prior request has finished will cancel the prior request

| Argument | Type | Notes |
|---|---|---|
| `shareCode` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.RequestBlueprintContentsForContext

**Versions:** Retail `[R---]`

```lua
C_HousingBlueprint.RequestBlueprintContentsForContext(shareCode, optionalHouseGUID?)
```

> Request the full contents of a specific Blueprint, either in context of a specific owned House or plot, or explicitly outside of any specific context; Typically used to update missing requirement info from previously-retrieved contents; See RequestBlueprintContents for other notes

| Argument | Type | Notes |
|---|---|---|
| `shareCode` | `cstring` |  |
| `optionalHouseGUID` | `WOWGUID?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.StartImportRoomBlueprint

**Versions:** Retail `[R---]`

```lua
C_HousingBlueprint.StartImportRoomBlueprint(shareCode)
```

> Start the process of importing a Room Blueprint. This will lead to Layout Mode being opened, so the player can then select an available door to attach the room to

| Argument | Type | Notes |
|---|---|---|
| `shareCode` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.UpdateBlueprintStringFromInput

**Versions:** Retail `[R---]`

```lua
updatedShareCode = C_HousingBlueprint.UpdateBlueprintStringFromInput(inputShareCode)
```

| Argument | Type | Notes |
|---|---|---|
| `inputShareCode` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `updatedShareCode` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [HOUSING_BLUEPRINTS_AVAILABILITY_CHANGED](#housing_blueprints_availability_changed) | ✓ | · | · | · |
| [HOUSING_BLUEPRINT_COLLECTION_FAILURE](#housing_blueprint_collection_failure) | ✓ | · | · | · |
| [HOUSING_BLUEPRINT_COLLECTION_RECEIVED](#housing_blueprint_collection_received) | ✓ | · | · | · |
| [HOUSING_BLUEPRINT_CONTENTS_FAILURE](#housing_blueprint_contents_failure) | ✓ | · | · | · |
| [HOUSING_BLUEPRINT_CONTENTS_RECEIVED](#housing_blueprint_contents_received) | ✓ | · | · | · |
| [HOUSING_BLUEPRINT_DELETE_FAILURE](#housing_blueprint_delete_failure) | ✓ | · | · | · |
| [HOUSING_BLUEPRINT_DELETE_SUCCESS](#housing_blueprint_delete_success) | ✓ | · | · | · |
| [HOUSING_BLUEPRINT_EXPORT_FAILURE](#housing_blueprint_export_failure) | ✓ | · | · | · |
| [HOUSING_BLUEPRINT_EXPORT_SUCCESS](#housing_blueprint_export_success) | ✓ | · | · | · |
| [HOUSING_BLUEPRINT_IMPORT_FAILURE](#housing_blueprint_import_failure) | ✓ | · | · | · |
| [HOUSING_BLUEPRINT_IMPORT_STARTED](#housing_blueprint_import_started) | ✓ | · | · | · |
| [HOUSING_BLUEPRINT_IMPORT_SUCCESS](#housing_blueprint_import_success) | ✓ | · | · | · |
| [HOUSING_BLUEPRINT_RENAME_FAILURE](#housing_blueprint_rename_failure) | ✓ | · | · | · |
| [HOUSING_BLUEPRINT_RENAME_SUCCESS](#housing_blueprint_rename_success) | ✓ | · | · | · |

### HOUSING_BLUEPRINTS_AVAILABILITY_CHANGED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### HOUSING_BLUEPRINT_COLLECTION_FAILURE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

### HOUSING_BLUEPRINT_COLLECTION_RECEIVED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `collection` | [`HousingBlueprintCollection`](HousingBlueprintConstants.md#housingblueprintcollection) |  |

Flags: `SynchronousEvent`

### HOUSING_BLUEPRINT_CONTENTS_FAILURE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `blueprintShareCode` | `string` |  |
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

### HOUSING_BLUEPRINT_CONTENTS_RECEIVED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `contentInfo` | [`HousingBlueprintContentInfo`](HousingBlueprintConstants.md#housingblueprintcontentinfo) |  |

Flags: `SynchronousEvent`

### HOUSING_BLUEPRINT_DELETE_FAILURE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `blueprintID` | `BigUInteger` |  |
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

### HOUSING_BLUEPRINT_DELETE_SUCCESS

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `blueprintID` | `BigUInteger` |  |

Flags: `SynchronousEvent`

### HOUSING_BLUEPRINT_EXPORT_FAILURE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

### HOUSING_BLUEPRINT_EXPORT_SUCCESS

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `blueprintShareCode` | `string` |  |

Flags: `SynchronousEvent`

### HOUSING_BLUEPRINT_IMPORT_FAILURE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

### HOUSING_BLUEPRINT_IMPORT_STARTED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### HOUSING_BLUEPRINT_IMPORT_SUCCESS

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### HOUSING_BLUEPRINT_RENAME_FAILURE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `blueprintID` | `BigUInteger` |  |
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

### HOUSING_BLUEPRINT_RENAME_SUCCESS

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `blueprintID` | `BigUInteger` |  |
| `name` | `string` |  |

Flags: `SynchronousEvent`
