# C_Sound

- **Present in:** all flavors
- **Namespace:** `C_Sound` (functions are called as `C_Sound.Name(...)`)
- **Blizzard system name(s):** Sound
- **Source file(s):** `SoundDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetSoundScaledVolume](#c_soundgetsoundscaledvolume) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPlaying](#c_soundisplaying) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayItemSound](#c_soundplayitemsound) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlaySound](#c_soundplaysound) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlaySoundWithOptions](#c_soundplaysoundwithoptions) | ✓ | ✓ | · | · | · |
| [PlayVocalErrorSound](#c_soundplayvocalerrorsound) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_Sound.GetSoundScaledVolume

**Versions:** all flavors `[FRETM]`

```lua
scaledVolume = C_Sound.GetSoundScaledVolume(soundHandle)
```

| Argument | Type | Notes |
|---|---|---|
| `soundHandle` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `scaledVolume` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Sound.IsPlaying

**Versions:** all flavors `[FRETM]`

```lua
isPlaying = C_Sound.IsPlaying(soundHandle)
```

| Argument | Type | Notes |
|---|---|---|
| `soundHandle` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isPlaying` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Sound.PlayItemSound

**Versions:** all flavors `[FRETM]`

```lua
C_Sound.PlayItemSound(soundType, itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `soundType` | `ItemSoundType` |  |
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Sound.PlaySound

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
success, soundHandle = C_Sound.PlaySound(soundKitID, uiSoundSubType, forceNoDuplicates, runFinishCallback, overridePriority?, volumeOverride?)
```

| Argument | Type | Notes |
|---|---|---|
| `soundKitID` | `number` |  |
| `uiSoundSubType` | `UISoundSubType` | default `g_defaultSI3UISoundSubTypeForLua` |
| `forceNoDuplicates` | `bool` | default `False` |
| `runFinishCallback` | `bool` | default `False` |
| `overridePriority` | `number?` |  |
| `volumeOverride` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `soundHandle` | `SoundHandle` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
success, soundHandle = C_Sound.PlaySound(soundKitID, uiSoundSubType, forceNoDuplicates, runFinishCallback, overridePriority?)
```

| Argument | Type | Notes |
|---|---|---|
| `soundKitID` | `number` |  |
| `uiSoundSubType` | `UISoundSubType` | default `g_defaultSI3UISoundSubTypeForLua` |
| `forceNoDuplicates` | `bool` | default `False` |
| `runFinishCallback` | `bool` | default `False` |
| `overridePriority` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `soundHandle` | `SoundHandle` |  |

Flags: `MayReturnNothing`

### C_Sound.PlaySoundWithOptions

**Versions:** Forever, Retail `[FR---]`

```lua
success, soundHandle = C_Sound.PlaySoundWithOptions(params)
```

| Argument | Type | Notes |
|---|---|---|
| `params` | [`PlaySoundParams`](#playsoundparams) |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `soundHandle` | `SoundHandle` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Sound.PlayVocalErrorSound

**Versions:** all flavors `[FRETM]`

```lua
C_Sound.PlayVocalErrorSound(vocalErrorSoundID)
```

| Argument | Type | Notes |
|---|---|---|
| `vocalErrorSoundID` | `Vocalerrorsounds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SOUNDKIT_FINISHED](#soundkit_finished) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SOUND_DEVICE_UPDATE](#sound_device_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### SOUNDKIT_FINISHED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `soundHandle` | `number` |  |

Flags: `SynchronousEvent`

### SOUND_DEVICE_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### PlaySoundParams

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `soundKitID` | `number` |  |
| `uiSoundSubType` | `UISoundSubType` | default `g_defaultSI3UISoundSubTypeForLua` |
| `forceNoDuplicates` | `bool` | default `False` |
| `runFinishCallback` | `bool` | default `False` |
| `overridePriority` | `number?` |  |
| `volumeOverride` | `number?` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `soundKitID` | `number` |  |
| `uiSoundSubType` | `UISoundSubType` | default `g_defaultSI3UISoundSubTypeForLua` |
| `forceNoDuplicates` | `bool` | default `False` |
| `runFinishCallback` | `bool` | default `False` |
| `overridePriority` | `number?` |  |

### PlaySoundResult

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `soundHandle` | `SoundHandle` |  |
