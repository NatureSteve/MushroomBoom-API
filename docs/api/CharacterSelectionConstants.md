# CharacterSelectionConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** CharacterSelectionConstants
- **Source file(s):** `CharacterSelectionConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### WarbandEventState

Lua: `Enum.WarbandEventState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `DelayingEvent` | 1 |
| `SheathingWeapon` | 2 |
| `DelayingStandStateTransition` | 3 |
| `StandStateTransitioning` | 4 |
| `ShowingWeapon` | 5 |
| `StandStateLooping` | 6 |
| `NumWarbandEventStates` | 7 |

### WarbandGroupFlags

Lua: `Enum.WarbandGroupFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Collapsed` | 1 |

### WarbandPlacementDisplayInfoType

Lua: `Enum.WarbandPlacementDisplayInfoType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Model` | 0 |
| `Creature` | 1 |
| `Item` | 2 |

### WarbandSceneAnimationEvent

Lua: `Enum.WarbandSceneAnimationEvent`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `StartingPose` | 0 |
| `Idle` | 1 |
| `Mouseover` | 2 |
| `Select` | 3 |
| `Deselect` | 4 |
| `Insert` | 5 |
| `EnterWorld` | 6 |
| `Spin` | 7 |
| `Poke` | 8 |
| `Ffx` | 9 |

### WarbandSceneAnimationSheatheState

Lua: `Enum.WarbandSceneAnimationSheatheState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Maintain` | 0 |
| `SheatheWeapons` | 1 |
| `ShowWeapons` | 2 |

### WarbandSceneAnimationStandState

Lua: `Enum.WarbandSceneAnimationStandState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Maintain` | 0 |
| `Stand` | 1 |
| `SitOnGround` | 2 |
| `Kneel` | 3 |
| `ReadyStance` | 4 |
| `SitOnChairLow` | 5 |
| `SitOnChairMedium` | 6 |
| `SitOnChairHigh` | 7 |
| `Sleep` | 8 |

### WarbandSceneAnimationStandStateFlags

Lua: `Enum.WarbandSceneAnimationStandStateFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Maintain` | 1 |
| `Stand` | 2 |
| `SitOnGround` | 4 |
| `Kneel` | 8 |
| `ReadyStance` | 16 |
| `SitOnChairLow` | 32 |
| `SitOnChairMedium` | 64 |
| `SitOnChairHigh` | 128 |
| `Sleep` | 256 |

### WarbandScenePlacementType

Lua: `Enum.WarbandScenePlacementType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Character` | 0 |
| `Pet` | 1 |
| `Chair` | 2 |
