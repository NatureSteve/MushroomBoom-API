# C_LFGList

- **Present in:** all flavors
- **Namespace:** `C_LFGList` (functions are called as `C_LFGList.Name(...)`)
- **Blizzard system name(s):** LFGList
- **Source file(s):** `LFGListInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanActiveEntryUseAutoAccept](#c_lfglistcanactiveentryuseautoaccept) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanCreateQuestGroup](#c_lfglistcancreatequestgroup) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanCreateScenarioGroup](#c_lfglistcancreatescenariogroup) | ✓ | ✓ | · | · | · |
| [ClearApplicationTextFields](#c_lfglistclearapplicationtextfields) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearCreationTextFields](#c_lfglistclearcreationtextfields) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearSearchTextFields](#c_lfglistclearsearchtextfields) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConfirmCensoredActiveEntry](#c_lfglistconfirmcensoredactiveentry) | ✓ | ✓ | · | · | · |
| [CopyActiveEntryInfoToCreationFields](#c_lfglistcopyactiveentryinfotocreationfields) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateListing](#c_lfglistcreatelisting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateScenarioListing](#c_lfglistcreatescenariolisting) | ✓ | ✓ | · | · | · |
| [DoesCensoredTextMatch](#c_lfglistdoescensoredtextmatch) | ✓ | ✓ | · | · | · |
| [DoesEntryTitleMatchPrebuiltTitle](#c_lfglistdoesentrytitlematchprebuilttitle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActiveEntryInfo](#c_lfglistgetactiveentryinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActivityFullName](#c_lfglistgetactivityfullname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActivityGroupInfo](#c_lfglistgetactivitygroupinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActivityInfoTable](#c_lfglistgetactivityinfotable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAdvancedFilter](#c_lfglistgetadvancedfilter) | ✓ | ✓ | · | · | · |
| [GetApplicantBestDungeonScore](#c_lfglistgetapplicantbestdungeonscore) | ✓ | ✓ | · | · | · |
| [GetApplicantDungeonScoreForListing](#c_lfglistgetapplicantdungeonscoreforlisting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetApplicantInfo](#c_lfglistgetapplicantinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetApplicantPvpRatingInfoForListing](#c_lfglistgetapplicantpvpratinginfoforlisting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAvailableActivityGroups](#c_lfglistgetavailableactivitygroups) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFilteredSearchResults](#c_lfglistgetfilteredsearchresults) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGroupLeaverCountsByRole](#c_lfglistgetgroupleavercountsbyrole) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetKeystoneForActivity](#c_lfglistgetkeystoneforactivity) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLfgCategoryInfo](#c_lfglistgetlfgcategoryinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOwnedKeystoneActivityAndGroupAndLevel](#c_lfglistgetownedkeystoneactivityandgroupandlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlaystyleString](#c_lfglistgetplaystylestring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPremadeGroupFinderStyle](#c_lfglistgetpremadegroupfinderstyle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSearchResultInfo](#c_lfglistgetsearchresultinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSearchResultLeaderInfo](#c_lfglistgetsearchresultleaderinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSearchResultPlayerInfo](#c_lfglistgetsearchresultplayerinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSearchResults](#c_lfglistgetsearchresults) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasActiveEntryInfo](#c_lfglisthasactiveentryinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasSearchResultInfo](#c_lfglisthassearchresultinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsCensoredActiveEntryUnresolved](#c_lfglistiscensoredactiveentryunresolved) | ✓ | ✓ | · | · | · |
| [IsPlayerAuthenticatedForLFG](#c_lfglistisplayerauthenticatedforlfg) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPlayerValidForEndgameFieldEdits](#c_lfglistisplayervalidforendgamefieldedits) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPremadeGroupFinderEnabled](#c_lfglistispremadegroupfinderenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ListingUsesEndgameEditRestrictions](#c_lfglistlistingusesendgameeditrestrictions) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ReportGroupAsAdvertisement](#c_lfglistreportgroupasadvertisement) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RevealCensoredActiveEntry](#c_lfglistrevealcensoredactiveentry) | ✓ | ✓ | · | · | · |
| [RevealCensoredSearchResult](#c_lfglistrevealcensoredsearchresult) | ✓ | ✓ | · | · | · |
| [SaveAdvancedFilter](#c_lfglistsaveadvancedfilter) | ✓ | ✓ | · | · | · |
| [Search](#c_lfglistsearch) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetEntryTitle](#c_lfglistsetentrytitle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSearchToActivity](#c_lfglistsetsearchtoactivity) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSearchToQuestID](#c_lfglistsetsearchtoquestid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSearchToScenarioID](#c_lfglistsetsearchtoscenarioid) | ✓ | ✓ | · | · | · |
| [UpdateListing](#c_lfglistupdatelisting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ValidateRequiredDungeonScore](#c_lfglistvalidaterequireddungeonscore) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ValidateRequiredPvpRatingForActivity](#c_lfglistvalidaterequiredpvpratingforactivity) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_LFGList.CanActiveEntryUseAutoAccept

**Versions:** all flavors `[FRETM]`

```lua
canUseAutoAccept = C_LFGList.CanActiveEntryUseAutoAccept()
```

| Return | Type | Notes |
|---|---|---|
| `canUseAutoAccept` | `bool` |  |

### C_LFGList.CanCreateQuestGroup

**Versions:** all flavors `[FRETM]`

```lua
canCreate = C_LFGList.CanCreateQuestGroup(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canCreate` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.CanCreateScenarioGroup

**Versions:** Forever, Retail `[FR---]`

```lua
canCreate = C_LFGList.CanCreateScenarioGroup(scenarioID)
```

| Argument | Type | Notes |
|---|---|---|
| `scenarioID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canCreate` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.ClearApplicationTextFields

**Versions:** all flavors `[FRETM]`

```lua
C_LFGList.ClearApplicationTextFields()
```

### C_LFGList.ClearCreationTextFields

**Versions:** all flavors `[FRETM]`

```lua
C_LFGList.ClearCreationTextFields()
```

### C_LFGList.ClearSearchTextFields

**Versions:** all flavors `[FRETM]`

```lua
C_LFGList.ClearSearchTextFields()
```

### C_LFGList.ConfirmCensoredActiveEntry

**Versions:** Forever, Retail `[FR---]`

```lua
C_LFGList.ConfirmCensoredActiveEntry()
```

### C_LFGList.CopyActiveEntryInfoToCreationFields

**Versions:** all flavors `[FRETM]`

```lua
C_LFGList.CopyActiveEntryInfoToCreationFields()
```

### C_LFGList.CreateListing

**Versions:** all flavors `[FRETM]`

```lua
success = C_LFGList.CreateListing(createData)
```

| Argument | Type | Notes |
|---|---|---|
| `createData` | [`LfgListingCreateData`](#lfglistingcreatedata) |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.CreateScenarioListing

**Versions:** Forever, Retail `[FR---]`

```lua
canCreate = C_LFGList.CreateScenarioListing(activityID, itemLevel, autoAccept, privateGroup, scenarioID)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `itemLevel` | `number` |  |
| `autoAccept` | `bool` |  |
| `privateGroup` | `bool` |  |
| `scenarioID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canCreate` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.DoesCensoredTextMatch

**Versions:** Forever, Retail `[FR---]`

```lua
isMatch = C_LFGList.DoesCensoredTextMatch(name, comment)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `comment` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `isMatch` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.DoesEntryTitleMatchPrebuiltTitle

**Versions:** all flavors `[FRETM]`

```lua
matches = C_LFGList.DoesEntryTitleMatchPrebuiltTitle(activityID, groupID, playstyle?, generalPlaystyle?)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `groupID` | `number` |  |
| `playstyle` | [`LFGEntryPlaystyle?`](LFGConstants.md#lfgentryplaystyle) |  |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle?`](LFGConstants.md#lfgentrygeneralplaystyle) |  |

| Return | Type | Notes |
|---|---|---|
| `matches` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetActiveEntryInfo

**Versions:** all flavors `[FRETM]`

```lua
entryData = C_LFGList.GetActiveEntryInfo()
```

| Return | Type | Notes |
|---|---|---|
| `entryData` | [`LfgEntryData`](#lfgentrydata) |  |

Flags: `MayReturnNothing`, `SecretInChatMessagingLockdown`

### C_LFGList.GetActivityFullName

**Versions:** all flavors `[FRETM]`

```lua
fullName = C_LFGList.GetActivityFullName(activityID, questID?, showWarmode?)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `questID` | `number?` |  |
| `showWarmode` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `fullName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetActivityGroupInfo

**Versions:** all flavors `[FRETM]`

```lua
name, orderIndex = C_LFGList.GetActivityGroupInfo(groupID)
```

| Argument | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `orderIndex` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetActivityInfoTable

**Versions:** all flavors `[FRETM]`

```lua
activityInfo = C_LFGList.GetActivityInfoTable(activityID, questID?, showWarmode?)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `questID` | `number?` |  |
| `showWarmode` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `activityInfo` | [`GroupFinderActivityInfo`](#groupfinderactivityinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetAdvancedFilter

**Versions:** Forever, Retail `[FR---]`

```lua
options = C_LFGList.GetAdvancedFilter()
```

| Return | Type | Notes |
|---|---|---|
| `options` | [`AdvancedFilterOptions`](#advancedfilteroptions) |  |

### C_LFGList.GetApplicantBestDungeonScore

**Versions:** Forever, Retail `[FR---]`

```lua
bestDungeonScoreForListing = C_LFGList.GetApplicantBestDungeonScore(localID, applicantIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `localID` | `number` |  |
| `applicantIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `bestDungeonScoreForListing` | [`BestDungeonScoreMapInfo`](#bestdungeonscoremapinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetApplicantDungeonScoreForListing

**Versions:** all flavors `[FRETM]`

```lua
bestDungeonScoreForListing = C_LFGList.GetApplicantDungeonScoreForListing(localID, applicantIndex, activityID)
```

| Argument | Type | Notes |
|---|---|---|
| `localID` | `number` |  |
| `applicantIndex` | `luaIndex` |  |
| `activityID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `bestDungeonScoreForListing` | [`BestDungeonScoreMapInfo`](#bestdungeonscoremapinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetApplicantInfo

**Versions:** all flavors `[FRETM]`

```lua
applicantData = C_LFGList.GetApplicantInfo(applicantID)
```

| Argument | Type | Notes |
|---|---|---|
| `applicantID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `applicantData` | [`LfgApplicantData`](#lfgapplicantdata) |  |

Flags: `MayReturnNothing`, `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetApplicantPvpRatingInfoForListing

**Versions:** all flavors `[FRETM]`

```lua
pvpRatingInfo = C_LFGList.GetApplicantPvpRatingInfoForListing(localID, applicantIndex, activityID)
```

| Argument | Type | Notes |
|---|---|---|
| `localID` | `number` |  |
| `applicantIndex` | `luaIndex` |  |
| `activityID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `pvpRatingInfo` | [`PvpRatingInfo`](#pvpratinginfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetAvailableActivityGroups

**Versions:** all flavors `[FRETM]`

```lua
activityIDs = C_LFGList.GetAvailableActivityGroups(categoryID, filter)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |
| `filter` | `number` | default `0` |

| Return | Type | Notes |
|---|---|---|
| `activityIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetFilteredSearchResults

**Versions:** all flavors `[FRETM]`

```lua
totalResultsFound, filteredResults = C_LFGList.GetFilteredSearchResults()
```

| Return | Type | Notes |
|---|---|---|
| `totalResultsFound` | `number` | default `0` |
| `filteredResults` | `number[]` |  |

### C_LFGList.GetGroupLeaverCountsByRole

**Versions:** all flavors `[FRETM]`

```lua
tankLeavers, healerLeavers, damageLeavers = C_LFGList.GetGroupLeaverCountsByRole()
```

| Return | Type | Notes |
|---|---|---|
| `tankLeavers` | `number` |  |
| `healerLeavers` | `number` |  |
| `damageLeavers` | `number` |  |

### C_LFGList.GetKeystoneForActivity

**Versions:** all flavors `[FRETM]`

```lua
level = C_LFGList.GetKeystoneForActivity(activityID)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `level` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetLfgCategoryInfo

**Versions:** all flavors `[FRETM]`

```lua
categoryData = C_LFGList.GetLfgCategoryInfo(categoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `categoryData` | [`LfgCategoryData`](#lfgcategorydata) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetOwnedKeystoneActivityAndGroupAndLevel

**Versions:** all flavors `[FRETM]`

```lua
activityID, groupID, keystoneLevel = C_LFGList.GetOwnedKeystoneActivityAndGroupAndLevel(getTimewalking)
```

| Argument | Type | Notes |
|---|---|---|
| `getTimewalking` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `groupID` | `number` |  |
| `keystoneLevel` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetPlaystyleString

**Versions:** all flavors `[FRETM]`

```lua
playstyleString = C_LFGList.GetPlaystyleString(playstyle, generalPlaystyle, activityInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `playstyle` | [`LFGEntryPlaystyle`](LFGConstants.md#lfgentryplaystyle) |  |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle`](LFGConstants.md#lfgentrygeneralplaystyle) |  |
| `activityInfo` | [`GroupFinderActivityInfo`](#groupfinderactivityinfo) |  |

| Return | Type | Notes |
|---|---|---|
| `playstyleString` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetPremadeGroupFinderStyle

**Versions:** all flavors `[FRETM]`

```lua
style = C_LFGList.GetPremadeGroupFinderStyle()
```

| Return | Type | Notes |
|---|---|---|
| `style` | [`PremadeGroupFinderStyle`](LFGConstants.md#premadegroupfinderstyle) |  |

### C_LFGList.GetSearchResultInfo

**Versions:** all flavors `[FRETM]`

```lua
searchResultData = C_LFGList.GetSearchResultInfo(searchResultID)
```

| Argument | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `searchResultData` | [`LfgSearchResultData`](#lfgsearchresultdata) |  |

Flags: `MayReturnNothing`, `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetSearchResultLeaderInfo

**Versions:** all flavors `[FRETM]`

```lua
leaderInfo = C_LFGList.GetSearchResultLeaderInfo(searchResultID)
```

| Argument | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `leaderInfo` | [`LfgSearchResultPlayerInfo`](#lfgsearchresultplayerinfo) |  |

Flags: `MayReturnNothing`, `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetSearchResultPlayerInfo

**Versions:** all flavors `[FRETM]`

```lua
playerInfo = C_LFGList.GetSearchResultPlayerInfo(searchResultID, memberIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |
| `memberIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `playerInfo` | [`LfgSearchResultPlayerInfo`](#lfgsearchresultplayerinfo) |  |

Flags: `MayReturnNothing`, `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetSearchResults

**Versions:** all flavors `[FRETM]`

```lua
totalResultsFound, results = C_LFGList.GetSearchResults()
```

| Return | Type | Notes |
|---|---|---|
| `totalResultsFound` | `number` | default `0` |
| `results` | `number[]` |  |

### C_LFGList.HasActiveEntryInfo

**Versions:** all flavors `[FRETM]`

```lua
hasActiveEntryInfo = C_LFGList.HasActiveEntryInfo()
```

| Return | Type | Notes |
|---|---|---|
| `hasActiveEntryInfo` | `bool` |  |

### C_LFGList.HasSearchResultInfo

**Versions:** all flavors `[FRETM]`

```lua
hasSearchResultInfo = C_LFGList.HasSearchResultInfo(searchResultID)
```

| Argument | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasSearchResultInfo` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.IsCensoredActiveEntryUnresolved

**Versions:** Forever, Retail `[FR---]`

```lua
isUnresolved = C_LFGList.IsCensoredActiveEntryUnresolved()
```

| Return | Type | Notes |
|---|---|---|
| `isUnresolved` | `bool` |  |

### C_LFGList.IsPlayerAuthenticatedForLFG

**Versions:** all flavors `[FRETM]`

```lua
isAuthenticated = C_LFGList.IsPlayerAuthenticatedForLFG(activityCategoryID?)
```

| Argument | Type | Notes |
|---|---|---|
| `activityCategoryID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `isAuthenticated` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.IsPlayerValidForEndgameFieldEdits

**Versions:** all flavors `[FRETM]`

```lua
isValid = C_LFGList.IsPlayerValidForEndgameFieldEdits()
```

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

### C_LFGList.IsPremadeGroupFinderEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_LFGList.IsPremadeGroupFinderEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_LFGList.ListingUsesEndgameEditRestrictions

**Versions:** all flavors `[FRETM]`

```lua
isEndgameListing = C_LFGList.ListingUsesEndgameEditRestrictions(activityID)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isEndgameListing` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.ReportGroupAsAdvertisement

**Versions:** all flavors `[FRETM]`

```lua
C_LFGList.ReportGroupAsAdvertisement(searchResultID)
```

| Argument | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.RevealCensoredActiveEntry

**Versions:** Forever, Retail `[FR---]`

```lua
C_LFGList.RevealCensoredActiveEntry()
```

### C_LFGList.RevealCensoredSearchResult

**Versions:** Forever, Retail `[FR---]`

```lua
C_LFGList.RevealCensoredSearchResult(searchResultID)
```

| Argument | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.SaveAdvancedFilter

**Versions:** Forever, Retail `[FR---]`

```lua
C_LFGList.SaveAdvancedFilter(options)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`AdvancedFilterOptions`](#advancedfilteroptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.Search

**Versions:** all flavors `[FRETM]`

```lua
C_LFGList.Search(categoryID, filter, preferredFilters, languageFilter?, searchCrossFactionListings?, advancedFilter?, activityIDsFilter?)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |
| `filter` | `number` | default `0` |
| `preferredFilters` | `number` | default `0` |
| `languageFilter` | [`WowLocale?`](#wowlocale) |  |
| `searchCrossFactionListings` | `bool?` | default `False` |
| `advancedFilter` | [`AdvancedFilterOptions?`](#advancedfilteroptions) |  |
| `activityIDsFilter` | `number[]?` | Activity IDs to filter by. |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.SetEntryTitle

**Versions:** all flavors `[FRETM]`

```lua
C_LFGList.SetEntryTitle(activityID, groupID, playstyle?, generalPlaystyle?)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `groupID` | `number` |  |
| `playstyle` | [`LFGEntryPlaystyle?`](LFGConstants.md#lfgentryplaystyle) |  |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle?`](LFGConstants.md#lfgentrygeneralplaystyle) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.SetSearchToActivity

**Versions:** all flavors `[FRETM]`

```lua
C_LFGList.SetSearchToActivity(activityID)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.SetSearchToQuestID

**Versions:** all flavors `[FRETM]`

```lua
C_LFGList.SetSearchToQuestID(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.SetSearchToScenarioID

**Versions:** Forever, Retail `[FR---]`

```lua
C_LFGList.SetSearchToScenarioID(scenarioID)
```

| Argument | Type | Notes |
|---|---|---|
| `scenarioID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.UpdateListing

**Versions:** all flavors `[FRETM]`

```lua
success = C_LFGList.UpdateListing(createData)
```

| Argument | Type | Notes |
|---|---|---|
| `createData` | [`LfgListingCreateData`](#lfglistingcreatedata) |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_LFGList.ValidateRequiredDungeonScore

**Versions:** all flavors `[FRETM]`

```lua
passes = C_LFGList.ValidateRequiredDungeonScore(dungeonScore)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonScore` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `passes` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.ValidateRequiredPvpRatingForActivity

**Versions:** all flavors `[FRETM]`

```lua
passes = C_LFGList.ValidateRequiredPvpRatingForActivity(activityID, rating)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `rating` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `passes` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [LFG_GROUP_DELISTED_LEADERSHIP_CHANGE](#lfg_group_delisted_leadership_change) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_LIST_ACTIVE_ENTRY_UPDATE](#lfg_list_active_entry_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_LIST_APPLICANT_LIST_UPDATED](#lfg_list_applicant_list_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_LIST_APPLICANT_UPDATED](#lfg_list_applicant_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_LIST_APPLICATION_STATUS_UPDATED](#lfg_list_application_status_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_LIST_AVAILABILITY_UPDATE](#lfg_list_availability_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_LIST_CENSORED_ACTIVE_ENTRY_UPDATE](#lfg_list_censored_active_entry_update) | ✓ | ✓ | · | · | · |
| [LFG_LIST_ENTRY_CREATION_FAILED](#lfg_list_entry_creation_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_LIST_ENTRY_EXPIRED_TIMEOUT](#lfg_list_entry_expired_timeout) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_LIST_ENTRY_EXPIRED_TOO_MANY_PLAYERS](#lfg_list_entry_expired_too_many_players) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_LIST_JOINED_GROUP](#lfg_list_joined_group) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_LIST_REVEALED_CENSORED_ACTIVE_ENTRY](#lfg_list_revealed_censored_active_entry) | ✓ | ✓ | · | · | · |
| [LFG_LIST_SEARCH_FAILED](#lfg_list_search_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_LIST_SEARCH_RESULTS_RECEIVED](#lfg_list_search_results_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_LIST_SEARCH_RESULT_UPDATED](#lfg_list_search_result_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_LIST_SHOW_SEARCH](#lfg_list_show_search) | ✓ | · | · | · | · |
| [LFG_LIST_UPDATE_SEARCH_RESULTS](#lfg_list_update_search_results) | ✓ | ✓ | ✓ | ✓ | ✓ |

### LFG_GROUP_DELISTED_LEADERSHIP_CHANGE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `listingName` | `string` |  |
| `automaticDelistTimeRemaining` | `number` |  |

Flags: `SynchronousEvent`

### LFG_LIST_ACTIVE_ENTRY_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `created` | `bool?` |  |

Flags: `SynchronousEvent`

### LFG_LIST_APPLICANT_LIST_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `newPendingEntry` | `bool?` |  |
| `newPendingEntryWithData` | `bool?` |  |

Flags: `SynchronousEvent`

### LFG_LIST_APPLICANT_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `applicantID` | `number` |  |

Flags: `SynchronousEvent`

### LFG_LIST_APPLICATION_STATUS_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |
| `newStatus` | `cstring` |  |
| `oldStatus` | `cstring` |  |
| `groupName` | `kstringLfgListChat` |  |

Flags: `SynchronousEvent`

### LFG_LIST_AVAILABILITY_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_LIST_CENSORED_ACTIVE_ENTRY_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `isCensored` | `bool` |  |

Flags: `SynchronousEvent`

### LFG_LIST_ENTRY_CREATION_FAILED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_LIST_ENTRY_EXPIRED_TIMEOUT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_LIST_ENTRY_EXPIRED_TOO_MANY_PLAYERS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_LIST_JOINED_GROUP

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |
| `groupName` | `kstringLfgListChat` |  |

Flags: `SynchronousEvent`

### LFG_LIST_REVEALED_CENSORED_ACTIVE_ENTRY

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### LFG_LIST_SEARCH_FAILED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `reason` | `cstring?` |  |

Flags: `SynchronousEvent`

### LFG_LIST_SEARCH_RESULTS_RECEIVED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_LIST_SEARCH_RESULT_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |

Flags: `SynchronousEvent`

### LFG_LIST_SHOW_SEARCH

**Versions:** Forever `[F----]`

| Payload | Type | Notes |
|---|---|---|
| `activityIDsFilter` | `number[]?` |  |
| `showAllLevelRanges` | `bool` |  |

Flags: `SynchronousEvent`

### LFG_LIST_UPDATE_SEARCH_RESULTS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### AdvancedFilterOptions

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `needsTank` | `bool` | default `False` |
| `needsHealer` | `bool` | default `False` |
| `needsDamage` | `bool` | default `False` |
| `needsMyClass` | `bool` | default `False` |
| `hasTank` | `bool` | default `False` |
| `hasHealer` | `bool` | default `False` |
| `activities` | `number[]` | Activity group IDs to filter by. |
| `minimumRating` | `number` | default `0` |
| `difficultyNormal` | `bool` | default `False` |
| `difficultyHeroic` | `bool` | default `False` |
| `difficultyMythic` | `bool` | default `False` |
| `difficultyMythicPlus` | `bool` | default `False` |
| `generalPlaystyle1` | `bool` | default `False` |
| `generalPlaystyle2` | `bool` | default `False` |
| `generalPlaystyle3` | `bool` | default `False` |
| `generalPlaystyle4` | `bool` | default `False` |

### BestDungeonScoreMapInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `mapScore` | `number` |  |
| `mapName` | `string` |  |
| `bestRunLevel` | `number` |  |
| `finishedSuccess` | `bool` |  |
| `bestRunDurationMs` | `number` |  |
| `bestLevelIncrement` | `number` |  |

### GroupFinderActivityInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `fullName` | `string` |  |
| `shortName` | `string` |  |
| `categoryID` | `number` |  |
| `groupFinderActivityGroupID` | `number` |  |
| `ilvlSuggestion` | `number` |  |
| `filters` | `number` |  |
| `minLevel` | `number` |  |
| `minLevelSuggestion` | `number` |  |
| `maxLevelSuggestion` | `number` |  |
| `maxNumPlayers` | `number` |  |
| `displayType` | [`LFGListDisplayType`](LFGConstants.md#lfglistdisplaytype) |  |
| `orderIndex` | `number` |  |
| `useHonorLevel` | `bool` |  |
| `showQuickJoinToast` | `bool` |  |
| `isMythicPlusActivity` | `bool` |  |
| `isRatedPvpActivity` | `bool` |  |
| `isCurrentRaidActivity` | `bool` |  |
| `isPvpActivity` | `bool` |  |
| `isMythicActivity` | `bool` |  |
| `allowCrossFaction` | `bool` |  |
| `isHeroicActivity` | `bool` |  |
| `isNormalActivity` | `bool` |  |
| `mapID` | `number` |  |
| `difficultyID` | `number` |  |
| `redirectedDifficultyID` | `number` |  |
| `useDungeonRoleExpectations` | `bool` |  |

### LfgApplicantData

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `applicantID` | `number` |  |
| `applicationStatus` | `cstring` | NeverSecret |
| `pendingApplicationStatus` | `cstring?` | NeverSecret |
| `numMembers` | `number` | NeverSecret |
| `isNew` | `bool` |  |
| `comment` | `kstringLfgListApplicant` |  |
| `displayOrderID` | `number` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `applicantID` | `number` |  |
| `applicationStatus` | `cstring` |  |
| `pendingApplicationStatus` | `cstring?` |  |
| `numMembers` | `number` |  |
| `isNew` | `bool` |  |
| `comment` | `kstringLfgListApplicant` |  |
| `displayOrderID` | `number` |  |

### LfgCategoryData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `searchPromptOverride` | `cstring?` |  |
| `separateRecommended` | `bool` |  |
| `autoChooseActivity` | `bool` |  |
| `preferCurrentArea` | `bool` |  |
| `showPlaystyleDropdown` | `bool` |  |
| `allowCrossFaction` | `bool` |  |

### LfgEntryData

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Field | Type | Notes |
|---|---|---|
| `activityIDs` | `number[]` | NeverSecret |
| `requiredItemLevel` | `number` |  |
| `requiredHonorLevel` | `number` |  |
| `name` | `kstringLfgListApplicant` |  |
| `comment` | `kstringLfgListApplicant` |  |
| `voiceChat` | `kstringLfgListApplicant` |  |
| `voiceMode` | [`LFGEntryVoiceMode`](LFGConstants.md#lfgentryvoicemode) |  |
| `censored` | `bool` |  |
| `duration` | `time_t` |  |
| `autoAccept` | `bool` |  |
| `privateGroup` | `bool` |  |
| `questID` | `number?` |  |
| `requiredDungeonScore` | `number?` |  |
| `requiredPvpRating` | `number?` |  |
| `playstyle` | [`LFGEntryPlaystyle?`](LFGConstants.md#lfgentryplaystyle) |  |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle?`](LFGConstants.md#lfgentrygeneralplaystyle) |  |
| `isCrossFactionListing` | `bool` |  |
| `newPlayerFriendly` | `bool` |  |

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `activityIDs` | `number[]` | NeverSecret |
| `requiredItemLevel` | `number` |  |
| `requiredHonorLevel` | `number` |  |
| `name` | `kstringLfgListApplicant` |  |
| `comment` | `kstringLfgListApplicant` |  |
| `voiceChat` | `kstringLfgListApplicant` |  |
| `censored` | `bool` |  |
| `duration` | `time_t` |  |
| `autoAccept` | `bool` |  |
| `privateGroup` | `bool` |  |
| `questID` | `number?` |  |
| `requiredDungeonScore` | `number?` |  |
| `requiredPvpRating` | `number?` |  |
| `playstyle` | [`LFGEntryPlaystyle?`](LFGConstants.md#lfgentryplaystyle) |  |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle?`](LFGConstants.md#lfgentrygeneralplaystyle) |  |
| `isCrossFactionListing` | `bool` |  |
| `newPlayerFriendly` | `bool` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `activityIDs` | `number[]` |  |
| `requiredItemLevel` | `number` |  |
| `requiredHonorLevel` | `number` |  |
| `name` | `kstringLfgListApplicant` |  |
| `comment` | `kstringLfgListApplicant` |  |
| `voiceChat` | `kstringLfgListApplicant` |  |
| `duration` | `time_t` |  |
| `autoAccept` | `bool` |  |
| `privateGroup` | `bool` |  |
| `questID` | `number?` |  |
| `requiredDungeonScore` | `number?` |  |
| `requiredPvpRating` | `number?` |  |
| `playstyle` | [`LFGEntryPlaystyle?`](LFGConstants.md#lfgentryplaystyle) |  |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle?`](LFGConstants.md#lfgentrygeneralplaystyle) |  |
| `isCrossFactionListing` | `bool` |  |
| `newPlayerFriendly` | `bool` |  |

### LfgListingCreateData

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Field | Type | Notes |
|---|---|---|
| `activityIDs` | `number[]` |  |
| `questID` | `number?` |  |
| `isAutoAccept` | `bool` | default `False` |
| `isCrossFactionListing` | `bool` | default `False` |
| `isPrivateGroup` | `bool` | default `False` |
| `newPlayerFriendly` | `bool` | default `False` |
| `playstyle` | [`LFGEntryPlaystyle`](LFGConstants.md#lfgentryplaystyle) | default `None` |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle`](LFGConstants.md#lfgentrygeneralplaystyle) | default `None` |
| `requiredDungeonScore` | `number` | default `0` |
| `requiredItemLevel` | `number` | default `0` |
| `requiredPvpRating` | `number` | default `0` |
| `voiceMode` | [`LFGEntryVoiceMode`](LFGConstants.md#lfgentryvoicemode) | default `None` |

**In Retail, Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `activityIDs` | `number[]` |  |
| `questID` | `number?` |  |
| `isAutoAccept` | `bool` | default `False` |
| `isCrossFactionListing` | `bool` | default `False` |
| `isPrivateGroup` | `bool` | default `False` |
| `newPlayerFriendly` | `bool` | default `False` |
| `playstyle` | [`LFGEntryPlaystyle`](LFGConstants.md#lfgentryplaystyle) | default `None` |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle`](LFGConstants.md#lfgentrygeneralplaystyle) | default `None` |
| `requiredDungeonScore` | `number` | default `0` |
| `requiredItemLevel` | `number` | default `0` |
| `requiredPvpRating` | `number` | default `0` |

### LfgSearchResultData

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Field | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |
| `activityIDs` | `number[]` |  |
| `leaderName` | `string?` |  |
| `name` | `kstringLfgListSearch` |  |
| `comment` | `kstringLfgListSearch` |  |
| `voiceChat` | `kstringLfgListSearch` |  |
| `voiceMode` | [`LFGEntryVoiceMode`](LFGConstants.md#lfgentryvoicemode) |  |
| `censored` | `bool` |  |
| `requiredItemLevel` | `number` |  |
| `requiredHonorLevel` | `number` |  |
| `hasSelf` | `bool` |  |
| `numMembers` | `number` |  |
| `numBNetFriends` | `number` |  |
| `numCharFriends` | `number` |  |
| `numGuildMates` | `number` |  |
| `isDelisted` | `bool` |  |
| `autoAccept` | `bool` |  |
| `isWarMode` | `bool` |  |
| `age` | `time_t` |  |
| `questID` | `number?` |  |
| `leaderOverallDungeonScore` | `number?` |  |
| `leaderDungeonScoreInfo` | [`BestDungeonScoreMapInfo[]`](#bestdungeonscoremapinfo) |  |
| `leaderBestDungeonScoreInfo` | [`BestDungeonScoreMapInfo?`](#bestdungeonscoremapinfo) |  |
| `leaderPvpRatingInfo` | [`PvpRatingInfo[]`](#pvpratinginfo) |  |
| `requiredDungeonScore` | `number?` |  |
| `requiredPvpRating` | `number?` |  |
| `playstyle` | [`LFGEntryPlaystyle?`](LFGConstants.md#lfgentryplaystyle) |  |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle?`](LFGConstants.md#lfgentrygeneralplaystyle) |  |
| `crossFactionListing` | `bool?` |  |
| `leaderFactionGroup` | `number` |  |
| `newPlayerFriendly` | `bool?` |  |
| `partyGUID` | `WOWGUID` | NeverSecret |

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |
| `activityIDs` | `number[]` |  |
| `leaderName` | `string?` |  |
| `name` | `kstringLfgListSearch` |  |
| `comment` | `kstringLfgListSearch` |  |
| `voiceChat` | `kstringLfgListSearch` |  |
| `censored` | `bool` |  |
| `requiredItemLevel` | `number` |  |
| `requiredHonorLevel` | `number` |  |
| `hasSelf` | `bool` |  |
| `numMembers` | `number` |  |
| `numBNetFriends` | `number` |  |
| `numCharFriends` | `number` |  |
| `numGuildMates` | `number` |  |
| `isDelisted` | `bool` |  |
| `autoAccept` | `bool` |  |
| `isWarMode` | `bool` |  |
| `age` | `time_t` |  |
| `questID` | `number?` |  |
| `leaderOverallDungeonScore` | `number?` |  |
| `leaderDungeonScoreInfo` | [`BestDungeonScoreMapInfo[]`](#bestdungeonscoremapinfo) |  |
| `leaderBestDungeonScoreInfo` | [`BestDungeonScoreMapInfo?`](#bestdungeonscoremapinfo) |  |
| `leaderPvpRatingInfo` | [`PvpRatingInfo[]`](#pvpratinginfo) |  |
| `requiredDungeonScore` | `number?` |  |
| `requiredPvpRating` | `number?` |  |
| `playstyle` | [`LFGEntryPlaystyle?`](LFGConstants.md#lfgentryplaystyle) |  |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle?`](LFGConstants.md#lfgentrygeneralplaystyle) |  |
| `crossFactionListing` | `bool?` |  |
| `leaderFactionGroup` | `number` |  |
| `newPlayerFriendly` | `bool?` |  |
| `partyGUID` | `WOWGUID` | NeverSecret |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |
| `activityIDs` | `number[]` |  |
| `leaderName` | `string?` |  |
| `name` | `kstringLfgListSearch` |  |
| `comment` | `kstringLfgListSearch` |  |
| `voiceChat` | `kstringLfgListSearch` |  |
| `requiredItemLevel` | `number` |  |
| `requiredHonorLevel` | `number` |  |
| `hasSelf` | `bool` |  |
| `numMembers` | `number` |  |
| `numBNetFriends` | `number` |  |
| `numCharFriends` | `number` |  |
| `numGuildMates` | `number` |  |
| `isDelisted` | `bool` |  |
| `autoAccept` | `bool` |  |
| `isWarMode` | `bool` |  |
| `age` | `time_t` |  |
| `questID` | `number?` |  |
| `leaderOverallDungeonScore` | `number?` |  |
| `leaderDungeonScoreInfo` | [`BestDungeonScoreMapInfo[]`](#bestdungeonscoremapinfo) |  |
| `leaderBestDungeonScoreInfo` | [`BestDungeonScoreMapInfo?`](#bestdungeonscoremapinfo) |  |
| `leaderPvpRatingInfo` | [`PvpRatingInfo[]`](#pvpratinginfo) |  |
| `requiredDungeonScore` | `number?` |  |
| `requiredPvpRating` | `number?` |  |
| `playstyle` | [`LFGEntryPlaystyle?`](LFGConstants.md#lfgentryplaystyle) |  |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle?`](LFGConstants.md#lfgentrygeneralplaystyle) |  |
| `crossFactionListing` | `bool?` |  |
| `leaderFactionGroup` | `number` |  |
| `newPlayerFriendly` | `bool?` |  |
| `partyGUID` | `WOWGUID` |  |

### LfgSearchResultPlayerInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string?` |  |
| `level` | `number?` |  |
| `areaName` | `cstring?` |  |
| `className` | `cstring` |  |
| `classFilename` | `cstring` |  |
| `specName` | `cstring?` |  |
| `assignedRole` | `cstring` |  |
| `lfgRoles` | [`LFGRoles`](LFGConstants.md#lfgroles) |  |
| `isLeader` | `bool` |  |
| `isLeaver` | `bool` | default `False` |

### PvpRatingInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `bracket` | `number` |  |
| `rating` | `number` |  |
| `activityName` | `string` |  |
| `tier` | `number` |  |

### WowLocale

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `enUS` | `bool` | default `False` |
| `koKR` | `bool` | default `False` |
| `frFR` | `bool` | default `False` |
| `deDE` | `bool` | default `False` |
| `zhCN` | `bool` | default `False` |
| `zhTW` | `bool` | default `False` |
| `esES` | `bool` | default `False` |
| `esMX` | `bool` | default `False` |
| `ruRU` | `bool` | default `False` |
| `ptBR` | `bool` | default `False` |
| `itIT` | `bool` | default `False` |
