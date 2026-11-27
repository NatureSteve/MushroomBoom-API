# C_ModelInfo

- **Present in:** all flavors
- **Namespace:** `C_ModelInfo` (functions are called as `C_ModelInfo.Name(...)`)
- **Blizzard system name(s):** ModelInfo
- **Source file(s):** `UIModelInfoDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AddActiveModelScene](#c_modelinfoaddactivemodelscene) | ✓ | ✓ | ✓ | ✓ |
| [AddActiveModelSceneActor](#c_modelinfoaddactivemodelsceneactor) | ✓ | ✓ | ✓ | ✓ |
| [ClearActiveModelScene](#c_modelinfoclearactivemodelscene) | ✓ | ✓ | ✓ | ✓ |
| [ClearActiveModelSceneActor](#c_modelinfoclearactivemodelsceneactor) | ✓ | ✓ | ✓ | ✓ |
| [GetModelSceneActorDisplayInfoByID](#c_modelinfogetmodelsceneactordisplayinfobyid) | ✓ | ✓ | ✓ | ✓ |
| [GetModelSceneActorInfoByID](#c_modelinfogetmodelsceneactorinfobyid) | ✓ | ✓ | ✓ | ✓ |
| [GetModelSceneCameraInfoByID](#c_modelinfogetmodelscenecamerainfobyid) | ✓ | ✓ | ✓ | ✓ |
| [GetModelSceneInfoByID](#c_modelinfogetmodelsceneinfobyid) | ✓ | ✓ | ✓ | ✓ |

### C_ModelInfo.AddActiveModelScene

**Versions:** all flavors `[RETM]`

```lua
C_ModelInfo.AddActiveModelScene(modelSceneFrame, modelSceneID)
```

> This function does nothing in public clients

| Argument | Type | Notes |
|---|---|---|
| `modelSceneFrame` | `ModelSceneFrame` |  |
| `modelSceneID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ModelInfo.AddActiveModelSceneActor

**Versions:** all flavors `[RETM]`

```lua
C_ModelInfo.AddActiveModelSceneActor(modelSceneFrameActor, modelSceneActorID)
```

> This function does nothing in public clients

| Argument | Type | Notes |
|---|---|---|
| `modelSceneFrameActor` | `ModelSceneFrameActor` |  |
| `modelSceneActorID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ModelInfo.ClearActiveModelScene

**Versions:** all flavors `[RETM]`

```lua
C_ModelInfo.ClearActiveModelScene(modelSceneFrame)
```

> This function does nothing in public clients

| Argument | Type | Notes |
|---|---|---|
| `modelSceneFrame` | `ModelSceneFrame` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ModelInfo.ClearActiveModelSceneActor

**Versions:** all flavors `[RETM]`

```lua
C_ModelInfo.ClearActiveModelSceneActor(modelSceneFrameActor)
```

> This function does nothing in public clients

| Argument | Type | Notes |
|---|---|---|
| `modelSceneFrameActor` | `ModelSceneFrameActor` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ModelInfo.GetModelSceneActorDisplayInfoByID

**Versions:** all flavors `[RETM]`

```lua
actorDisplayInfo = C_ModelInfo.GetModelSceneActorDisplayInfoByID(modelActorDisplayID)
```

| Argument | Type | Notes |
|---|---|---|
| `modelActorDisplayID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `actorDisplayInfo` | [`UIModelSceneActorDisplayInfo`](#uimodelsceneactordisplayinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ModelInfo.GetModelSceneActorInfoByID

**Versions:** all flavors `[RETM]`

```lua
actorInfo = C_ModelInfo.GetModelSceneActorInfoByID(modelActorID)
```

| Argument | Type | Notes |
|---|---|---|
| `modelActorID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `actorInfo` | [`UIModelSceneActorInfo`](#uimodelsceneactorinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ModelInfo.GetModelSceneCameraInfoByID

**Versions:** all flavors `[RETM]`

```lua
modelSceneCameraInfo = C_ModelInfo.GetModelSceneCameraInfoByID(modelSceneCameraID)
```

| Argument | Type | Notes |
|---|---|---|
| `modelSceneCameraID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `modelSceneCameraInfo` | [`UIModelSceneCameraInfo`](#uimodelscenecamerainfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ModelInfo.GetModelSceneInfoByID

**Versions:** all flavors `[RETM]`

```lua
modelSceneType, modelCameraIDs, modelActorsIDs, flags = C_ModelInfo.GetModelSceneInfoByID(modelSceneID)
```

| Argument | Type | Notes |
|---|---|---|
| `modelSceneID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `modelSceneType` | [`ModelSceneType`](UIModelInfoShared.md#modelscenetype) |  |
| `modelCameraIDs` | `number[]` |  |
| `modelActorsIDs` | `number[]` |  |
| `flags` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [UI_MODEL_SCENE_INFO_UPDATED](#ui_model_scene_info_updated) | ✓ | ✓ | ✓ | ✓ |

### UI_MODEL_SCENE_INFO_UPDATED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### UIModelSceneActorDisplayInfo

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `animation` | `number` |  |
| `animationVariation` | `number` |  |
| `animSpeed` | `number` |  |
| `animationKitID` | `number?` |  |
| `spellVisualKitID` | `number?` |  |
| `alpha` | `number` |  |
| `scale` | `number` |  |

### UIModelSceneActorInfo

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `modelActorID` | `number` |  |
| `scriptTag` | `cstring` |  |
| `position` | `vector3 (Vector3DMixin)` |  |
| `yaw` | `number` |  |
| `pitch` | `number` |  |
| `roll` | `number` |  |
| `normalizeScaleAggressiveness` | `number?` |  |
| `useCenterForOriginX` | `bool` |  |
| `useCenterForOriginY` | `bool` |  |
| `useCenterForOriginZ` | `bool` |  |
| `modelActorDisplayID` | `number?` |  |

### UIModelSceneCameraInfo

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `modelSceneCameraID` | `number` |  |
| `scriptTag` | `cstring` |  |
| `cameraType` | `cstring` |  |
| `target` | `vector3 (Vector3DMixin)` |  |
| `yaw` | `number` |  |
| `pitch` | `number` |  |
| `roll` | `number` |  |
| `zoomDistance` | `number` |  |
| `minZoomDistance` | `number` |  |
| `maxZoomDistance` | `number` |  |
| `zoomedTargetOffset` | `vector3 (Vector3DMixin)` |  |
| `zoomedYawOffset` | `number` |  |
| `zoomedPitchOffset` | `number` |  |
| `zoomedRollOffset` | `number` |  |
| `flags` | [`ModelSceneSetting`](UIModelInfoShared.md#modelscenesetting) |  |
