# C_GuildInfo

- **Present in:** all flavors
- **Namespace:** `C_GuildInfo` (functions are called as `C_GuildInfo.Name(...)`)
- **Blizzard system name(s):** GuildInfo
- **Source file(s):** `GuildInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AreGuildEventsEnabled](#c_guildinfoareguildeventsenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanEditOfficerNote](#c_guildinfocaneditofficernote) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanSpeakInGuildChat](#c_guildinfocanspeakinguildchat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanViewOfficerNote](#c_guildinfocanviewofficernote) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Demote](#c_guildinfodemote) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Disband](#c_guildinfodisband) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGuildNewsInfo](#c_guildinfogetguildnewsinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGuildRankOrder](#c_guildinfogetguildrankorder) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGuildTabardInfo](#c_guildinfogetguildtabardinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInfoText](#c_guildinfogetinfotext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMOTD](#c_guildinfogetmotd) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPreferredPlaySettings](#c_guildinfogetpreferredplaysettings) | ✓ | ✓ | · | · | · |
| [GetPreferredPlaySettingsFeatures](#c_guildinfogetpreferredplaysettingsfeatures) | ✓ | ✓ | · | · | · |
| [GuildControlGetRankFlags](#c_guildinfoguildcontrolgetrankflags) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GuildRoster](#c_guildinfoguildroster) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Invite](#c_guildinfoinvite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDiscordStreamSeparate](#c_guildinfoisdiscordstreamseparate) | ✓ | ✓ | · | · | · |
| [IsEncounterGuildNewsEnabled](#c_guildinfoisencounterguildnewsenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGuildOfficer](#c_guildinfoisguildofficer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGuildRankAssignmentAllowed](#c_guildinfoisguildrankassignmentallowed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGuildReputationEnabled](#c_guildinfoisguildreputationenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Leave](#c_guildinfoleave) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MemberExistsByName](#c_guildinfomemberexistsbyname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Promote](#c_guildinfopromote) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QueryGuildMemberRecipes](#c_guildinfoqueryguildmemberrecipes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QueryGuildMembersForRecipe](#c_guildinfoqueryguildmembersforrecipe) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveFromGuild](#c_guildinforemovefromguild) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestGuildRename](#c_guildinforequestguildrename) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestGuildRenameRefund](#c_guildinforequestguildrenamerefund) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestPreferredPlaySettings](#c_guildinforequestpreferredplaysettings) | ✓ | ✓ | · | · | · |
| [RequestRenameNameCheck](#c_guildinforequestrenamenamecheck) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestRenameStatus](#c_guildinforequestrenamestatus) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetGuildRankOrder](#c_guildinfosetguildrankorder) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetInfoText](#c_guildinfosetinfotext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetLeader](#c_guildinfosetleader) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMOTD](#c_guildinfosetmotd) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetNote](#c_guildinfosetnote) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPreferredPlaySettings](#c_guildinfosetpreferredplaysettings) | ✓ | ✓ | · | · | · |
| [Uninvite](#c_guildinfouninvite) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_GuildInfo.AreGuildEventsEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_GuildInfo.AreGuildEventsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_GuildInfo.CanEditOfficerNote

**Versions:** all flavors `[FRETM]`

```lua
canEditOfficerNote = C_GuildInfo.CanEditOfficerNote()
```

| Return | Type | Notes |
|---|---|---|
| `canEditOfficerNote` | `bool` |  |

### C_GuildInfo.CanSpeakInGuildChat

**Versions:** all flavors `[FRETM]`

```lua
canSpeakInGuildChat = C_GuildInfo.CanSpeakInGuildChat()
```

| Return | Type | Notes |
|---|---|---|
| `canSpeakInGuildChat` | `bool` |  |

### C_GuildInfo.CanViewOfficerNote

**Versions:** all flavors `[FRETM]`

```lua
canViewOfficerNote = C_GuildInfo.CanViewOfficerNote()
```

| Return | Type | Notes |
|---|---|---|
| `canViewOfficerNote` | `bool` |  |

### C_GuildInfo.Demote

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.Demote(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.Disband

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.Disband()
```

### C_GuildInfo.GetGuildNewsInfo

**Versions:** all flavors `[FRETM]`

```lua
newsInfo = C_GuildInfo.GetGuildNewsInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `newsInfo` | [`GuildNewsInfo`](#guildnewsinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.GetGuildRankOrder

**Versions:** all flavors `[FRETM]`

```lua
rankOrder = C_GuildInfo.GetGuildRankOrder(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `rankOrder` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.GetGuildTabardInfo

**Versions:** all flavors `[FRETM]`

```lua
tabardInfo = C_GuildInfo.GetGuildTabardInfo(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `tabardInfo` | [`GuildTabardInfo?`](GuildInfoShared.md#guildtabardinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.GetInfoText

**Versions:** all flavors `[FRETM]`

```lua
infoText = C_GuildInfo.GetInfoText()
```

| Return | Type | Notes |
|---|---|---|
| `infoText` | `string` |  |

Flags: `HasRestrictions`

### C_GuildInfo.GetMOTD

**Versions:** all flavors `[FRETM]`

```lua
motd = C_GuildInfo.GetMOTD()
```

| Return | Type | Notes |
|---|---|---|
| `motd` | `string` |  |

Flags: `HasRestrictions`

### C_GuildInfo.GetPreferredPlaySettings

**Versions:** Forever, Retail `[FR---]`

```lua
loaded, preferredLocaleID, preferredDatacenterLocalityID, lastPreferredLocaleChangeDate, lastPreferredDatacenterLocalityChangeDate, changeCooldownDays = C_GuildInfo.GetPreferredPlaySettings()
```

| Return | Type | Notes |
|---|---|---|
| `loaded` | `bool` |  |
| `preferredLocaleID` | `number` |  |
| `preferredDatacenterLocalityID` | `number` |  |
| `lastPreferredLocaleChangeDate` | `time_t` |  |
| `lastPreferredDatacenterLocalityChangeDate` | `time_t` |  |
| `changeCooldownDays` | `number` |  |

### C_GuildInfo.GetPreferredPlaySettingsFeatures

**Versions:** Forever, Retail `[FR---]`

```lua
canChangeLocale, canChangeDatacenterLocality = C_GuildInfo.GetPreferredPlaySettingsFeatures()
```

| Return | Type | Notes |
|---|---|---|
| `canChangeLocale` | `bool` |  |
| `canChangeDatacenterLocality` | `bool` |  |

### C_GuildInfo.GuildControlGetRankFlags

**Versions:** all flavors `[FRETM]`

```lua
permissions = C_GuildInfo.GuildControlGetRankFlags(rankOrder)
```

| Argument | Type | Notes |
|---|---|---|
| `rankOrder` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `permissions` | `bool[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.GuildRoster

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.GuildRoster()
```

### C_GuildInfo.Invite

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.Invite(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.IsDiscordStreamSeparate

**Versions:** Forever, Retail `[FR---]`

```lua
separateStream = C_GuildInfo.IsDiscordStreamSeparate()
```

| Return | Type | Notes |
|---|---|---|
| `separateStream` | `bool` |  |

### C_GuildInfo.IsEncounterGuildNewsEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_GuildInfo.IsEncounterGuildNewsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_GuildInfo.IsGuildOfficer

**Versions:** all flavors `[FRETM]`

```lua
isOfficer = C_GuildInfo.IsGuildOfficer()
```

| Return | Type | Notes |
|---|---|---|
| `isOfficer` | `bool` |  |

### C_GuildInfo.IsGuildRankAssignmentAllowed

**Versions:** all flavors `[FRETM]`

```lua
isGuildRankAssignmentAllowed = C_GuildInfo.IsGuildRankAssignmentAllowed(guid, rankOrder)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |
| `rankOrder` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isGuildRankAssignmentAllowed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.IsGuildReputationEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_GuildInfo.IsGuildReputationEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_GuildInfo.Leave

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.Leave()
```

### C_GuildInfo.MemberExistsByName

**Versions:** all flavors `[FRETM]`

```lua
exists = C_GuildInfo.MemberExistsByName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `exists` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.Promote

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.Promote(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.QueryGuildMemberRecipes

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.QueryGuildMemberRecipes(guildMemberGUID, skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `guildMemberGUID` | `WOWGUID` |  |
| `skillLineID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.QueryGuildMembersForRecipe

**Versions:** all flavors `[FRETM]`

```lua
updatedRecipeSpellID = C_GuildInfo.QueryGuildMembersForRecipe(skillLineID, recipeSpellID, recipeLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |
| `recipeSpellID` | `number` |  |
| `recipeLevel` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `updatedRecipeSpellID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.RemoveFromGuild

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.RemoveFromGuild(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_GuildInfo.RequestGuildRename

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.RequestGuildRename(desiredName)
```

| Argument | Type | Notes |
|---|---|---|
| `desiredName` | `cstring` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_GuildInfo.RequestGuildRenameRefund

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.RequestGuildRenameRefund()
```

Flags: `HasRestrictions`

### C_GuildInfo.RequestPreferredPlaySettings

**Versions:** Forever, Retail `[FR---]`

```lua
startedSuccessfully = C_GuildInfo.RequestPreferredPlaySettings()
```

| Return | Type | Notes |
|---|---|---|
| `startedSuccessfully` | `bool` |  |

### C_GuildInfo.RequestRenameNameCheck

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.RequestRenameNameCheck(desiredName)
```

| Argument | Type | Notes |
|---|---|---|
| `desiredName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.RequestRenameStatus

**Versions:** all flavors `[FRETM]`

```lua
ableToRequest = C_GuildInfo.RequestRenameStatus()
```

| Return | Type | Notes |
|---|---|---|
| `ableToRequest` | `bool` |  |

### C_GuildInfo.SetGuildRankOrder

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.SetGuildRankOrder(guid, rankOrder)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |
| `rankOrder` | `luaIndex` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_GuildInfo.SetInfoText

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.SetInfoText(infoText)
```

| Argument | Type | Notes |
|---|---|---|
| `infoText` | `cstring` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_GuildInfo.SetLeader

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.SetLeader(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.SetMOTD

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.SetMOTD(motd)
```

| Argument | Type | Notes |
|---|---|---|
| `motd` | `cstring` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_GuildInfo.SetNote

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.SetNote(guid, note, isPublic)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |
| `note` | `cstring` |  |
| `isPublic` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_GuildInfo.SetPreferredPlaySettings

**Versions:** Forever, Retail `[FR---]`

```lua
startedSuccessfully = C_GuildInfo.SetPreferredPlaySettings(preferredLocaleID, preferredDatacenterLocalityID)
```

| Argument | Type | Notes |
|---|---|---|
| `preferredLocaleID` | `number` | default `0` |
| `preferredDatacenterLocalityID` | `number` | default `0` |

| Return | Type | Notes |
|---|---|---|
| `startedSuccessfully` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.Uninvite

**Versions:** all flavors `[FRETM]`

```lua
C_GuildInfo.Uninvite(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CLOSE_TABARD_FRAME](#close_tabard_frame) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DISABLE_DECLINE_GUILD_INVITE](#disable_decline_guild_invite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENABLE_DECLINE_GUILD_INVITE](#enable_decline_guild_invite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILDTABARD_UPDATE](#guildtabard_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_CHALLENGE_COMPLETED](#guild_challenge_completed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_CHALLENGE_UPDATED](#guild_challenge_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_EVENT_LOG_UPDATE](#guild_event_log_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_INVITE_CANCEL](#guild_invite_cancel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_INVITE_REQUEST](#guild_invite_request) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_MOTD](#guild_motd) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_NEWS_UPDATE](#guild_news_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_PARTY_STATE_UPDATED](#guild_party_state_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_PREFERRED_PLAY_SETTINGS_UPDATED](#guild_preferred_play_settings_updated) | ✓ | ✓ | · | · | · |
| [GUILD_RANKS_UPDATE](#guild_ranks_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_RANKS_UPDATE_ACTIVE_PLAYER](#guild_ranks_update_active_player) | ✓ | ✓ | · | · | · |
| [GUILD_RECIPE_KNOWN_BY_MEMBERS](#guild_recipe_known_by_members) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_REGISTRAR_CLOSED](#guild_registrar_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_REGISTRAR_SHOW](#guild_registrar_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_RENAME_NAME_CHECK](#guild_rename_name_check) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_RENAME_REFUND_RESULT](#guild_rename_refund_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_RENAME_REQUIRED](#guild_rename_required) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_RENAME_STATUS_UPDATE](#guild_rename_status_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_REWARDS_LIST](#guild_rewards_list) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_REWARDS_LIST_UPDATE](#guild_rewards_list_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_ROSTER_UPDATE](#guild_roster_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILD_TRADESKILL_UPDATE](#guild_tradeskill_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OPEN_TABARD_FRAME](#open_tabard_frame) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_GUILD_UPDATE](#player_guild_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [REQUESTED_GUILD_RENAME_RESULT](#requested_guild_rename_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [REQUIRED_GUILD_RENAME_RESULT](#required_guild_rename_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TABARD_CANSAVE_CHANGED](#tabard_cansave_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TABARD_SAVE_PENDING](#tabard_save_pending) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UNIT_GUILD_LEVEL](#unit_guild_level) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CLOSE_TABARD_FRAME

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### DISABLE_DECLINE_GUILD_INVITE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ENABLE_DECLINE_GUILD_INVITE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILDTABARD_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILD_CHALLENGE_COMPLETED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `challengeType` | `number` |  |
| `currentCount` | `number` |  |
| `maxCount` | `number` |  |
| `goldAwarded` | `number` |  |

Flags: `SynchronousEvent`

### GUILD_CHALLENGE_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILD_EVENT_LOG_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILD_INVITE_CANCEL

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILD_INVITE_REQUEST

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `inviter` | `cstring` |  |
| `guildName` | `cstring` |  |
| `guildAchievementPoints` | `number` |  |
| `oldGuildName` | `cstring` |  |
| `isNewGuild` | `bool?` |  |
| `tabardInfo` | [`GuildTabardInfo?`](GuildInfoShared.md#guildtabardinfo) |  |

Flags: `SynchronousEvent`

### GUILD_MOTD

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `motdText` | `cstring` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

### GUILD_NEWS_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### GUILD_PARTY_STATE_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `inGuildParty` | `bool` |  |

Flags: `SynchronousEvent`

### GUILD_PREFERRED_PLAY_SETTINGS_UPDATED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `status` | `PreferredPlaySettingsStatus` |  |
| `preferredLocaleID` | `number` |  |
| `preferredDatacenterLocalityID` | `number` |  |
| `lastPreferredLocaleChangeDate` | `time_t` |  |
| `lastPreferredDatacenterLocalityChangeDate` | `time_t` |  |

Flags: `SynchronousEvent`

### GUILD_RANKS_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILD_RANKS_UPDATE_ACTIVE_PLAYER

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GUILD_RECIPE_KNOWN_BY_MEMBERS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILD_REGISTRAR_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILD_REGISTRAR_SHOW

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILD_RENAME_NAME_CHECK

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `desiredName` | `cstring` |  |
| `status` | [`GuildErrorType`](GuildConstants.md#guilderrortype) |  |
| `nameErrorToken` | `cstring?` |  |

Flags: `SynchronousEvent`

### GUILD_RENAME_REFUND_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `guildName` | `cstring` |  |
| `status` | [`GuildErrorType`](GuildConstants.md#guilderrortype) |  |

Flags: `SynchronousEvent`

### GUILD_RENAME_REQUIRED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `flagSet` | `bool` |  |

Flags: `SynchronousEvent`

### GUILD_RENAME_STATUS_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `status` | [`GuildRenameStatus`](#guildrenamestatus) |  |

Flags: `SynchronousEvent`

### GUILD_REWARDS_LIST

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILD_REWARDS_LIST_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### GUILD_ROSTER_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `canRequestRosterUpdate` | `bool` |  |

Flags: `SynchronousEvent`

### GUILD_TRADESKILL_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### OPEN_TABARD_FRAME

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_GUILD_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`

### REQUESTED_GUILD_RENAME_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `newName` | `cstring` |  |
| `status` | [`GuildErrorType`](GuildConstants.md#guilderrortype) |  |

Flags: `SynchronousEvent`

### REQUIRED_GUILD_RENAME_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent`

### TABARD_CANSAVE_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TABARD_SAVE_PENDING

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UNIT_GUILD_LEVEL

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `newLevel` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### GuildNewsInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `isSticky` | `bool` |  |
| `isHeader` | `bool` |  |
| `newsType` | `number` |  |
| `whoText` | `string?` |  |
| `whatText` | `string?` |  |
| `newsDataID` | `number` |  |
| `data` | `number[]` |  |
| `weekday` | `number` |  |
| `day` | `number` |  |
| `month` | `number` |  |
| `year` | `number` |  |
| `guildMembersPresent` | `number` |  |

### GuildRenameStatus

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `isNameChangeEnabled` | `bool` |  |
| `isPlayerGuildMaster` | `bool` |  |
| `refundEligibleEndTime` | `time_t` |  |
| `nextRenameTime` | `time_t` |  |
| `renamePrice` | `WOWMONEY` |  |
| `refundAmount` | `WOWMONEY` |  |
| `currentGuildMoney` | `WOWMONEY` |  |
| `result` | [`GuildErrorType`](GuildConstants.md#guilderrortype) |  |
| `oldGuildName` | `cstring` |  |
| `reservedName` | `cstring` |  |
| `reservedNameExpirationTime` | `time_t` |  |
