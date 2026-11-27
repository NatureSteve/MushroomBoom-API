# C_ScriptedAnimations

- **Present in:** all flavors
- **Namespace:** `C_ScriptedAnimations` (functions are called as `C_ScriptedAnimations.Name(...)`)
- **Blizzard system name(s):** ScriptedAnimations
- **Source file(s):** `ScriptedAnimationsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAllScriptedAnimationEffects](#c_scriptedanimationsgetallscriptedanimationeffects) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_ScriptedAnimations.GetAllScriptedAnimationEffects

**Versions:** all flavors `[FRETM]`

```lua
scriptedAnimationEffects = C_ScriptedAnimations.GetAllScriptedAnimationEffects()
```

| Return | Type | Notes |
|---|---|---|
| `scriptedAnimationEffects` | [`ScriptedAnimationEffect[]`](#scriptedanimationeffect) |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SCRIPTED_ANIMATIONS_UPDATE](#scripted_animations_update) | ✓ | ✓ | · | · | · |

### SCRIPTED_ANIMATIONS_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ScriptedAnimationBehavior

Lua: `Enum.ScriptedAnimationBehavior`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `TargetShake` | 1 |
| `TargetKnockBack` | 2 |
| `SourceRecoil` | 3 |
| `SourceCollideWithTarget` | 4 |
| `UIParentShake` | 5 |

### ScriptedAnimationEffect

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `visual` | `fileID` |  |
| `visualScale` | `number` |  |
| `duration` | `number` |  |
| `trajectory` | [`ScriptedAnimationTrajectory`](#scriptedanimationtrajectory) |  |
| `yawRadians` | `number` |  |
| `pitchRadians` | `number` |  |
| `rollRadians` | `number` |  |
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |
| `offsetZ` | `number` |  |
| `animation` | `number` |  |
| `animationSpeed` | `number` |  |
| `alpha` | `number` |  |
| `useTargetAsSource` | `bool` |  |
| `startBehavior` | [`ScriptedAnimationBehavior?`](#scriptedanimationbehavior) |  |
| `startSoundKitID` | `number?` |  |
| `finishEffectID` | `number?` |  |
| `finishBehavior` | [`ScriptedAnimationBehavior?`](#scriptedanimationbehavior) |  |
| `finishSoundKitID` | `number?` |  |
| `startAlphaFade` | `number?` |  |
| `startAlphaFadeDuration` | `number?` |  |
| `endAlphaFade` | `number?` |  |
| `endAlphaFadeDuration` | `number?` |  |
| `animationStartOffset` | `number?` |  |
| `loopingSoundKitID` | `number?` |  |
| `particleOverrideScale` | `number?` |  |

### ScriptedAnimationFlags

Lua: `Enum.ScriptedAnimationFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `UseTargetAsSource` | 1 |

### ScriptedAnimationTrajectory

Lua: `Enum.ScriptedAnimationTrajectory`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `AtSource` | 0 |
| `AtTarget` | 1 |
| `Straight` | 2 |
| `CurveLeft` | 3 |
| `CurveRight` | 4 |
| `CurveRandom` | 5 |
| `HalfwayBetween` | 6 |
