# C_EncounterWarnings

- **Present in:** all flavors
- **Namespace:** `C_EncounterWarnings` (functions are called as `C_EncounterWarnings.Name(...)`)
- **Blizzard system name(s):** EncounterWarnings
- **Source file(s):** `EncounterWarningsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetColorForSeverity](#c_encounterwarningsgetcolorforseverity) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEditModeWarningInfo](#c_encounterwarningsgeteditmodewarninginfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayCustomSoundsWhenHidden](#c_encounterwarningsgetplaycustomsoundswhenhidden) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSoundKitForSeverity](#c_encounterwarningsgetsoundkitforseverity) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetWarningsShown](#c_encounterwarningsgetwarningsshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsFeatureAvailable](#c_encounterwarningsisfeatureavailable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsFeatureEnabled](#c_encounterwarningsisfeatureenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlaySound](#c_encounterwarningsplaysound) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPlayCustomSoundsWhenHidden](#c_encounterwarningssetplaycustomsoundswhenhidden) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetWarningsShown](#c_encounterwarningssetwarningsshown) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_EncounterWarnings.GetColorForSeverity

**Versions:** all flavors `[FRETM]`

```lua
color = C_EncounterWarnings.GetColorForSeverity(severity)
```

| Argument | Type | Notes |
|---|---|---|
| `severity` | [`EncounterEventSeverity`](DungeonEncounterConstants.md#encountereventseverity) |  |

| Return | Type | Notes |
|---|---|---|
| `color` | `colorRGBA (ColorMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterWarnings.GetEditModeWarningInfo

**Versions:** all flavors `[FRETM]`

```lua
warningInfo = C_EncounterWarnings.GetEditModeWarningInfo(severity)
```

| Argument | Type | Notes |
|---|---|---|
| `severity` | [`EncounterEventSeverity`](DungeonEncounterConstants.md#encountereventseverity) |  |

| Return | Type | Notes |
|---|---|---|
| `warningInfo` | [`EncounterWarningInfo`](#encounterwarninginfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterWarnings.GetPlayCustomSoundsWhenHidden

**Versions:** all flavors `[FRETM]`

```lua
play = C_EncounterWarnings.GetPlayCustomSoundsWhenHidden()
```

> Returns true if custom sound alerts are allowed to play for hidden warning messages.

| Return | Type | Notes |
|---|---|---|
| `play` | `bool` |  |

### C_EncounterWarnings.GetSoundKitForSeverity

**Versions:** all flavors `[FRETM]`

```lua
soundKitID = C_EncounterWarnings.GetSoundKitForSeverity(severity)
```

| Argument | Type | Notes |
|---|---|---|
| `severity` | [`EncounterEventSeverity`](DungeonEncounterConstants.md#encountereventseverity) |  |

| Return | Type | Notes |
|---|---|---|
| `soundKitID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterWarnings.GetWarningsShown

**Versions:** all flavors `[FRETM]`

```lua
shown = C_EncounterWarnings.GetWarningsShown()
```

> Returns true if text messages for encounter events are allowed to be shown.

| Return | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

### C_EncounterWarnings.IsFeatureAvailable

**Versions:** all flavors `[FRETM]`

```lua
isAvailable = C_EncounterWarnings.IsFeatureAvailable()
```

| Return | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_EncounterWarnings.IsFeatureEnabled

**Versions:** all flavors `[FRETM]`

```lua
isAvailableAndEnabled = C_EncounterWarnings.IsFeatureEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isAvailableAndEnabled` | `bool` |  |

### C_EncounterWarnings.PlaySound

**Versions:** all flavors `[FRETM]`

```lua
soundHandle = C_EncounterWarnings.PlaySound(severity)
```

| Argument | Type | Notes |
|---|---|---|
| `severity` | [`EncounterEventSeverity`](DungeonEncounterConstants.md#encountereventseverity) |  |

| Return | Type | Notes |
|---|---|---|
| `soundHandle` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EncounterWarnings.SetPlayCustomSoundsWhenHidden

**Versions:** all flavors `[FRETM]`

```lua
C_EncounterWarnings.SetPlayCustomSoundsWhenHidden(play)
```

> Controls whether custom sound alerts for encounter events are allowed to play for warning messages that are hidden.

| Argument | Type | Notes |
|---|---|---|
| `play` | `bool` | If true, allow playing custom sound alerts. Note that sound alerts will not be played if the encounter warnings feature has been disabled. |

Flags: `SecretArguments=NotAllowed`

### C_EncounterWarnings.SetWarningsShown

**Versions:** all flavors `[FRETM]`

```lua
C_EncounterWarnings.SetWarningsShown(shown)
```

> Controls whether text messages for encounter events are allowed to be shown.

| Argument | Type | Notes |
|---|---|---|
| `shown` | `bool` | If false, hides all warning messages in the default UI. |

Flags: `SecretArguments=NotAllowed`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ENCOUNTER_WARNING](#encounter_warning) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ENCOUNTER_WARNING

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `encounterWarningInfo` | [`EncounterWarningInfo`](#encounterwarninginfo) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### EncounterWarningInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `text` | `cstring` | SecretValue |
| `casterGUID` | `WOWGUID` | SecretValue |
| `casterName` | `cstring` | SecretValue |
| `targetGUID` | `WOWGUID` | SecretValue |
| `targetName` | `cstring` | SecretValue |
| `iconFileID` | `number` | SecretValue |
| `tooltipSpellID` | `number` | SecretValue |
| `isDeadly` | `bool` | SecretValue |
| `color` | `colorRGBA (ColorMixin)` | SecretValue |
| `duration` | `Seconds` |  |
| `severity` | [`EncounterEventSeverity`](DungeonEncounterConstants.md#encountereventseverity) |  |
| `shouldPlaySound` | `bool` |  |
| `shouldShowChatMessage` | `bool` |  |
| `shouldShowWarning` | `bool` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `casterGUID` | `WOWGUID` |  |
| `casterName` | `cstring` |  |
| `targetGUID` | `WOWGUID` |  |
| `targetName` | `cstring` |  |
| `iconFileID` | `number` |  |
| `tooltipSpellID` | `number` |  |
| `isDeadly` | `bool` |  |
| `color` | `colorRGBA (ColorMixin)` |  |
| `duration` | `DurationSeconds` |  |
| `severity` | [`EncounterEventSeverity`](DungeonEncounterConstants.md#encountereventseverity) |  |
| `shouldPlaySound` | `bool` |  |
| `shouldShowChatMessage` | `bool` |  |
| `shouldShowWarning` | `bool` |  |
