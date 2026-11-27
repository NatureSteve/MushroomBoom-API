# WowCSConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** WowCSConstants
- **Source file(s):** `WowCSConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### FragmentID

Lua: `Enum.FragmentID`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `MirrorState` | 0 |
| `AuthMirrorState` | 1 |
| `EntityPosition` | 2 |
| `CgObject` | 3 |
| `JamDispatcher` | 4 |
| `HeartbeatData` | 5 |
| `FTransportLink` | 6 |
| `ClientObservablesData` | 7 |
| `TimerQueues` | 8 |
| `TransferSuspensionData` | 9 |
| `DeferredMessages` | 10 |
| `FPersistableJamServers` | 11 |
| `FPlayerJamServers` | 12 |
| `FLootObjectList` | 13 |
| `FPlayerOwnershipLink` | 14 |
| `FUnitAreaTriggerLink` | 15 |
| `Actor` | 16 |
| `FPhaseShiftData` | 17 |
| `FVendor` | 18 |
| `MirroredObjectC` | 19 |
| `FMeshObjectData` | 20 |
| `FHousingDecor` | 21 |
| `FHousingRoom` | 22 |
| `FHousingRoomComponentMesh` | 23 |
| `FHousingPlayerHouse` | 24 |
| `FHousingHouseDecorSet` | 25 |
| `FHousingHouseRoomSet` | 26 |
| `FHousingDecorProxy` | 27 |
| `FJamHousingCornerstone` | 28 |
| `FHousingDecorActor` | 29 |
| `FHousingPlotAreaTrigger` | 30 |
| `FNeighborhoodMirrorData` | 31 |
| `FMirroredPositionData` | 32 |
| `FPlayerHouseInfo` | 33 |
| `FHousingStorageMirrorData` | 34 |
| `FHousingFixture` | 35 |
| `FHousingHouseFixtureSet` | 36 |
| `Timer` | 37 |
| `FPlayerInitiativeInfo` | 38 |
| `FNeighborhoodStateData` | 39 |
| `FUnitAIGroupLink` | 40 |
| `FPathingDynamicLinks` | 41 |
| `FPathingDoor` | 42 |
| `FWorldStateListenerData` | 43 |
| `FMapObject` | 44 |
| `TagItem` | 200 |
| `TagContainer` | 201 |
| `TagAzeriteEmpoweredItem` | 202 |
| `TagAzeriteItem` | 203 |
| `TagUnit` | 204 |
| `TagPlayer` | 205 |
| `TagGameObject` | 206 |
| `TagDynamicObject` | 207 |
| `TagCorpse` | 208 |
| `TagAreaTrigger` | 209 |
| `TagSceneObject` | 210 |
| `TagConversation` | 211 |
| `TagAIGroup` | 212 |
| `TagScenario` | 213 |
| `TagLootObject` | 214 |
| `TagActivePlayer` | 215 |
| `TagActiveClientS` | 216 |
| `TagActiveObjectC` | 217 |
| `TagVisibleObjectC` | 218 |
| `TagUnitVehicle` | 219 |
| `TagHousingRoom` | 220 |
| `TagMeshObject` | 221 |
| `TagHousingSubdivisionObject` | 222 |
| `TagHousingPoolObject` | 223 |
| `TagHouseExteriorPiece` | 224 |
| `TagHouseExteriorRoot` | 225 |
| `TagHousingDecorProxyGameObject` | 226 |
| `TestFragment_1` | 250 |
| `TestFragment_2` | 251 |
| `TestFragment_3` | 252 |
| `TestFragment_4` | 253 |
| `TestFragment_5` | 254 |
| `ReservedArchetypeSeparator` | 255 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `MirrorState` | 0 |
| `EntityPosition` | 1 |
| `CgObject` | 2 |
| `JamDispatcher` | 3 |
| `HeartbeatData` | 4 |
| `FTransportLink` | 5 |
| `ClientObservablesData` | 6 |
| `TimerQueues` | 7 |
| `TransferSuspensionData` | 8 |
| `DeferredMessages` | 9 |
| `FPersistableJamServers` | 10 |
| `FPlayerJamServers` | 11 |
| `FLootObjectList` | 12 |
| `FPlayerOwnershipLink` | 13 |
| `FUnitAreaTriggerLink` | 14 |
| `Actor` | 15 |
| `FPhaseShiftData` | 16 |
| `FVendor` | 17 |
| `MirroredObjectC` | 18 |
| `FMeshObjectData` | 19 |
| `FHousingDecor` | 20 |
| `FHousingRoom` | 21 |
| `FHousingRoomComponentMesh` | 22 |
| `FHousingPlayerHouse` | 23 |
| `FHousingHouseDecorSet` | 24 |
| `FHousingHouseRoomSet` | 25 |
| `FHousingDecorProxy` | 26 |
| `FJamHousingCornerstone` | 27 |
| `FHousingDecorActor` | 28 |
| `FHousingPlotAreaTrigger` | 29 |
| `FNeighborhoodMirrorData` | 30 |
| `FMirroredPositionData` | 31 |
| `FPlayerHouseInfo` | 32 |
| `FHousingStorageMirrorData` | 33 |
| `FHousingFixture` | 34 |
| `FHousingHouseFixtureSet` | 35 |
| `Timer` | 36 |
| `FPlayerInitiativeInfo` | 37 |
| `FNeighborhoodStateData` | 38 |
| `FUnitAIGroupLink` | 39 |
| `FPathingDynamicLinks` | 40 |
| `FPathingDoor` | 41 |
| `TagItem` | 200 |
| `TagContainer` | 201 |
| `TagAzeriteEmpoweredItem` | 202 |
| `TagAzeriteItem` | 203 |
| `TagUnit` | 204 |
| `TagPlayer` | 205 |
| `TagGameObject` | 206 |
| `TagDynamicObject` | 207 |
| `TagCorpse` | 208 |
| `TagAreaTrigger` | 209 |
| `TagSceneObject` | 210 |
| `TagConversation` | 211 |
| `TagAIGroup` | 212 |
| `TagScenario` | 213 |
| `TagLootObject` | 214 |
| `TagActivePlayer` | 215 |
| `TagActiveClientS` | 216 |
| `TagActiveObjectC` | 217 |
| `TagVisibleObjectC` | 218 |
| `TagUnitVehicle` | 219 |
| `TagHousingRoom` | 220 |
| `TagMeshObject` | 221 |
| `TagHousingSubdivisionObject` | 222 |
| `TagHousingPoolObject` | 223 |
| `TagHouseExteriorPiece` | 224 |
| `TagHouseExteriorRoot` | 225 |
| `TagHousingDecorProxyGameObject` | 226 |
| `TestFragment_1` | 250 |
| `TestFragment_2` | 251 |
| `TestFragment_3` | 252 |
| `TestFragment_4` | 253 |
| `TestFragment_5` | 254 |
| `ReservedArchetypeSeparator` | 255 |
