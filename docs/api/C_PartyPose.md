# C_PartyPose

- **Present in:** all flavors
- **Namespace:** `C_PartyPose` (functions are called as `C_PartyPose.Name(...)`)
- **Blizzard system name(s):** PartyPose
- **Source file(s):** `PartyPoseUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ExtraAction](#c_partyposeextraaction) | ✓ | ✓ | · | · | · |
| [GetPartyPoseInfoByID](#c_partyposegetpartyposeinfobyid) | ✓ | ✓ | · | · | · |
| [GetPartyPoseInfoByMapID](#c_partyposegetpartyposeinfobymapid) | ✓ | ✓ | · | · | · |
| [HasExtraAction](#c_partyposehasextraaction) | ✓ | ✓ | · | · | · |

### C_PartyPose.ExtraAction

**Versions:** Forever, Retail `[FR---]`

```lua
C_PartyPose.ExtraAction(partyPoseID)
```

| Argument | Type | Notes |
|---|---|---|
| `partyPoseID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyPose.GetPartyPoseInfoByID

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_PartyPose.GetPartyPoseInfoByID(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`PartyPoseInfo`](#partyposeinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PartyPose.GetPartyPoseInfoByMapID

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_PartyPose.GetPartyPoseInfoByMapID(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`PartyPoseInfo`](#partyposeinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PartyPose.HasExtraAction

**Versions:** Forever, Retail `[FR---]`

```lua
hasExtraAction = C_PartyPose.HasExtraAction(partyPoseID)
```

| Argument | Type | Notes |
|---|---|---|
| `partyPoseID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasExtraAction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SHOW_PARTY_POSE_UI](#show_party_pose_ui) | ✓ | ✓ | ✓ | ✓ | ✓ |

### SHOW_PARTY_POSE_UI

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `won` | `bool` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### PartyPoseInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `partyPoseID` | `number` |  |
| `mapID` | `number` |  |
| `widgetSetID` | `number?` |  |
| `victoryModelSceneID` | `number` |  |
| `defeatModelSceneID` | `number` |  |
| `victorySoundKitID` | `number` |  |
| `defeatSoundKitID` | `number` |  |
| `uiTextureKit` | `textureKit?` |  |
| `titleText` | `string?` |  |
| `extraButtonText` | `string?` |  |
| `flags` | [`PartyPoseFlags`](PartyPoseUIConstants.md#partyposeflags) |  |
