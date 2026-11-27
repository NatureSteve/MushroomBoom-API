# C_RecentAllies

- **Present in:** all flavors
- **Namespace:** `C_RecentAllies` (functions are called as `C_RecentAllies.Name(...)`)
- **Blizzard system name(s):** RecentAllies
- **Source file(s):** `RecentAlliesDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CanSetRecentAllyNote](#c_recentalliescansetrecentallynote) | ✓ | ✓ | ✓ | ✓ |
| [GetRecentAllies](#c_recentalliesgetrecentallies) | ✓ | ✓ | ✓ | ✓ |
| [GetRecentAllyByFullName](#c_recentalliesgetrecentallybyfullname) | ✓ | ✓ | ✓ | ✓ |
| [GetRecentAllyByGUID](#c_recentalliesgetrecentallybyguid) | ✓ | ✓ | ✓ | ✓ |
| [IsRecentAllyByFullName](#c_recentalliesisrecentallybyfullname) | ✓ | ✓ | ✓ | ✓ |
| [IsRecentAllyByGUID](#c_recentalliesisrecentallybyguid) | ✓ | ✓ | ✓ | ✓ |
| [IsRecentAllyDataReady](#c_recentalliesisrecentallydataready) | ✓ | ✓ | ✓ | ✓ |
| [IsRecentAllyPinned](#c_recentalliesisrecentallypinned) | ✓ | ✓ | ✓ | ✓ |
| [IsSystemEnabled](#c_recentalliesissystemenabled) | ✓ | ✓ | ✓ | ✓ |
| [IsSystemSupported](#c_recentalliesissystemsupported) | ✓ | ✓ | ✓ | ✓ |
| [SearchRecentAllies](#c_recentalliessearchrecentallies) | ✓ | · | · | · |
| [SetRecentAllyNote](#c_recentalliessetrecentallynote) | ✓ | ✓ | ✓ | ✓ |
| [SetRecentAllyPinned](#c_recentalliessetrecentallypinned) | ✓ | ✓ | ✓ | ✓ |
| [TryRequestRecentAlliesData](#c_recentalliestryrequestrecentalliesdata) | ✓ | ✓ | ✓ | ✓ |

### C_RecentAllies.CanSetRecentAllyNote

**Versions:** all flavors `[RETM]`

```lua
canSetNote = C_RecentAllies.CanSetRecentAllyNote(characterGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `characterGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `canSetNote` | `bool` |  |

Flags: `RequiresRecentAllies`, `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.GetRecentAllies

**Versions:** all flavors `[RETM]`

```lua
recentAlliesData = C_RecentAllies.GetRecentAllies()
```

| Return | Type | Notes |
|---|---|---|
| `recentAlliesData` | [`RecentAllyData[]`](#recentallydata) |  |

Flags: `RequiresRecentAllies`

### C_RecentAllies.GetRecentAllyByFullName

**Versions:** all flavors `[RETM]`

```lua
recentAllyData = C_RecentAllies.GetRecentAllyByFullName(fullCharacterName)
```

| Argument | Type | Notes |
|---|---|---|
| `fullCharacterName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `recentAllyData` | [`RecentAllyData?`](#recentallydata) |  |

Flags: `RequiresRecentAllies`, `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.GetRecentAllyByGUID

**Versions:** all flavors `[RETM]`

```lua
recentAllyData = C_RecentAllies.GetRecentAllyByGUID(characterGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `characterGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `recentAllyData` | [`RecentAllyData?`](#recentallydata) |  |

Flags: `RequiresRecentAllies`, `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.IsRecentAllyByFullName

**Versions:** all flavors `[RETM]`

```lua
isRecentAlly = C_RecentAllies.IsRecentAllyByFullName(fullCharacterName)
```

| Argument | Type | Notes |
|---|---|---|
| `fullCharacterName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `isRecentAlly` | `bool` |  |

Flags: `RequiresRecentAllies`, `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.IsRecentAllyByGUID

**Versions:** all flavors `[RETM]`

```lua
isRecentAlly = C_RecentAllies.IsRecentAllyByGUID(characterGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `characterGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `isRecentAlly` | `bool` |  |

Flags: `RequiresRecentAllies`, `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.IsRecentAllyDataReady

**Versions:** all flavors `[RETM]`

```lua
isReady = C_RecentAllies.IsRecentAllyDataReady()
```

| Return | Type | Notes |
|---|---|---|
| `isReady` | `bool` |  |

Flags: `RequiresRecentAllies`

### C_RecentAllies.IsRecentAllyPinned

**Versions:** all flavors `[RETM]`

```lua
isPinned = C_RecentAllies.IsRecentAllyPinned(characterGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `characterGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `isPinned` | `bool` |  |

Flags: `RequiresRecentAllies`, `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.IsSystemEnabled

**Versions:** all flavors `[RETM]`

```lua
isRecentAllySystemEnabled = C_RecentAllies.IsSystemEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isRecentAllySystemEnabled` | `bool` |  |

### C_RecentAllies.IsSystemSupported

**Versions:** all flavors `[RETM]`

```lua
isRecentAllySystemSupported = C_RecentAllies.IsSystemSupported()
```

| Return | Type | Notes |
|---|---|---|
| `isRecentAllySystemSupported` | `bool` |  |

### C_RecentAllies.SearchRecentAllies

**Versions:** Retail `[R---]`

```lua
recentAlliesData = C_RecentAllies.SearchRecentAllies(searchInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `searchInfo` | [`RecentAlliesSearchInfo`](#recentalliessearchinfo) |  |

| Return | Type | Notes |
|---|---|---|
| `recentAlliesData` | [`RecentAllyData[]`](#recentallydata) |  |

Flags: `RequiresRecentAllies`, `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.SetRecentAllyNote

**Versions:** all flavors `[RETM]`

```lua
C_RecentAllies.SetRecentAllyNote(characterGUID, note)
```

| Argument | Type | Notes |
|---|---|---|
| `characterGUID` | `WOWGUID` |  |
| `note` | `cstring` |  |

Flags: `RequiresRecentAllies`, `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.SetRecentAllyPinned

**Versions:** all flavors `[RETM]`

```lua
C_RecentAllies.SetRecentAllyPinned(characterGUID, isPinned)
```

| Argument | Type | Notes |
|---|---|---|
| `characterGUID` | `WOWGUID` |  |
| `isPinned` | `bool` |  |

Flags: `RequiresRecentAllies`, `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.TryRequestRecentAlliesData

**Versions:** all flavors `[RETM]`

```lua
C_RecentAllies.TryRequestRecentAlliesData()
```

Flags: `RequiresRecentAllies`, `HasRestrictions`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [LET_RECENT_ALLIES_SEE_LOCATION_SETTING_UPDATED](#let_recent_allies_see_location_setting_updated) | ✓ | ✓ | ✓ | ✓ |
| [RECENT_ALLIES_CACHE_UPDATE](#recent_allies_cache_update) | ✓ | ✓ | ✓ | ✓ |
| [RECENT_ALLIES_DATA_READY](#recent_allies_data_ready) | ✓ | ✓ | ✓ | ✓ |
| [RECENT_ALLIES_SYSTEM_STATUS_UPDATED](#recent_allies_system_status_updated) | ✓ | ✓ | ✓ | ✓ |
| [RECENT_ALLY_DATA_UPDATED](#recent_ally_data_updated) | ✓ | ✓ | ✓ | ✓ |

### LET_RECENT_ALLIES_SEE_LOCATION_SETTING_UPDATED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### RECENT_ALLIES_CACHE_UPDATE

**Versions:** all flavors `[RETM]`

No payload.

Flags: `UniqueEvent`

### RECENT_ALLIES_DATA_READY

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### RECENT_ALLIES_SYSTEM_STATUS_UPDATED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### RECENT_ALLY_DATA_UPDATED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `characterGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### RecentAlliesSearchInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `searchText` | `string` |  |
| `isOnline` | `bool` |  |
| `isDND` | `bool` |  |
| `isAFK` | `bool` |  |
| `isOffline` | `bool` |  |
| `interests` | [`RecentAlliesFriendTag[]`](RecentAlliesConstants.md#recentalliesfriendtag) |  |

### RecentAllyCharacterData

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |
| `name` | `string` |  |
| `fullName` | `string` |  |
| `realmName` | `string` |  |
| `level` | `number` |  |
| `classID` | `number` |  |
| `raceID` | `number` |  |
| `sex` | [`UnitSex`](UnitSexConstants.md#unitsex) |  |

### RecentAllyData

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `stateData` | [`RecentAllyStateData`](#recentallystatedata) |  |
| `characterData` | [`RecentAllyCharacterData`](#recentallycharacterdata) |  |
| `interactionData` | [`RecentAllyInteractionData`](#recentallyinteractiondata) |  |

### RecentAllyInteraction

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `type` | [`RolodexType`](RolodexConstants.md#rolodextype) |  |
| `description` | `cstring` |  |
| `timestamp` | `time_t` |  |
| `contextData` | [`RecentAllyInteractionContextData`](#recentallyinteractioncontextdata) |  |

### RecentAllyInteractionContextData

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number?` |  |
| `locationName` | `cstring?` |  |
| `activityDifficultyID` | `number?` |  |
| `activityDifficultyLevel` | `number?` |  |

### RecentAllyInteractionData

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `interactions` | [`RecentAllyInteraction[]`](#recentallyinteraction) |  |
| `note` | `string?` |  |

### RecentAllyStateData

*Structure* · **Versions:** all flavors `[RETM]`

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `isOnline` | `bool` |  |
| `isDND` | `bool` |  |
| `isAFK` | `bool` |  |
| `isConvertedLegacyFriend` | `bool` |  |
| `pinExpirationDate` | `time_t?` |  |
| `friendRequestSentThisSession` | `bool` |  |
| `currentLocation` | `string?` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `isOnline` | `bool` |  |
| `isDND` | `bool` |  |
| `isAFK` | `bool` |  |
| `pinExpirationDate` | `time_t?` |  |
| `friendRequestSentThisSession` | `bool` |  |
| `currentLocation` | `string?` |  |

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|
| `RequiresRecentAllies` | Precondition | ReturnNothing | ✓ | ✓ | ✓ | ✓ |
