# C_CampaignInfo

- **Present in:** Forever, Retail
- **Namespace:** `C_CampaignInfo` (functions are called as `C_CampaignInfo.Name(...)`)
- **Blizzard system name(s):** WarCampaign
- **Source file(s):** `WarCampaignDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAvailableCampaigns](#c_campaigninfogetavailablecampaigns) | ✓ | ✓ | · | · | · |
| [GetCampaignChapterInfo](#c_campaigninfogetcampaignchapterinfo) | ✓ | ✓ | · | · | · |
| [GetCampaignID](#c_campaigninfogetcampaignid) | ✓ | ✓ | · | · | · |
| [GetCampaignInfo](#c_campaigninfogetcampaigninfo) | ✓ | ✓ | · | · | · |
| [GetChapterIDs](#c_campaigninfogetchapterids) | ✓ | ✓ | · | · | · |
| [GetCurrentChapterID](#c_campaigninfogetcurrentchapterid) | ✓ | ✓ | · | · | · |
| [GetFailureReason](#c_campaigninfogetfailurereason) | ✓ | ✓ | · | · | · |
| [GetState](#c_campaigninfogetstate) | ✓ | ✓ | · | · | · |
| [IsCampaignQuest](#c_campaigninfoiscampaignquest) | ✓ | ✓ | · | · | · |
| [SortAsNormalQuest](#c_campaigninfosortasnormalquest) | ✓ | ✓ | · | · | · |

### C_CampaignInfo.GetAvailableCampaigns

**Versions:** Forever, Retail `[FR---]`

```lua
campaignIDs = C_CampaignInfo.GetAvailableCampaigns()
```

| Return | Type | Notes |
|---|---|---|
| `campaignIDs` | `number[]` |  |

### C_CampaignInfo.GetCampaignChapterInfo

**Versions:** Forever, Retail `[FR---]`

```lua
campaignChapterInfo = C_CampaignInfo.GetCampaignChapterInfo(campaignChapterID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignChapterID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `campaignChapterInfo` | [`CampaignChapterInfo?`](#campaignchapterinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CampaignInfo.GetCampaignID

**Versions:** Forever, Retail `[FR---]`

```lua
campaignID = C_CampaignInfo.GetCampaignID(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CampaignInfo.GetCampaignInfo

**Versions:** Forever, Retail `[FR---]`

```lua
campaignInfo = C_CampaignInfo.GetCampaignInfo(campaignID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `campaignInfo` | [`CampaignInfo?`](#campaigninfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CampaignInfo.GetChapterIDs

**Versions:** Forever, Retail `[FR---]`

```lua
chapterIDs = C_CampaignInfo.GetChapterIDs(campaignID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `chapterIDs` | `number[]?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CampaignInfo.GetCurrentChapterID

**Versions:** Forever, Retail `[FR---]`

```lua
currentChapterID = C_CampaignInfo.GetCurrentChapterID(campaignID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `currentChapterID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CampaignInfo.GetFailureReason

**Versions:** Forever, Retail `[FR---]`

```lua
failureReason = C_CampaignInfo.GetFailureReason(campaignID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `failureReason` | [`CampaignFailureReason?`](#campaignfailurereason) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CampaignInfo.GetState

**Versions:** Forever, Retail `[FR---]`

```lua
state = C_CampaignInfo.GetState(campaignID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `state` | [`CampaignState`](#campaignstate) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CampaignInfo.IsCampaignQuest

**Versions:** Forever, Retail `[FR---]`

```lua
isCampaignQuest = C_CampaignInfo.IsCampaignQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isCampaignQuest` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CampaignInfo.SortAsNormalQuest

**Versions:** Forever, Retail `[FR---]`

```lua
sortAsNormalQuest = C_CampaignInfo.SortAsNormalQuest(campaignID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `sortAsNormalQuest` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### CampaignChapterInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `rewardQuestID` | `number` |  |

### CampaignFailureReason

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `questID` | `number?` |  |
| `mapID` | `number?` |  |

### CampaignInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `uiTextureKit` | `textureKit` |  |
| `isWarCampaign` | `bool` |  |
| `usesNormalQuestIcons` | `bool` |  |
| `isContainerCampaign` | `bool` |  |
| `sortAsNormalQuest` | `bool` |  |
| `hideFutureChapters` | `bool` |  |

### CampaignState

Lua: `Enum.CampaignState`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Invalid` | 0 |
| `Complete` | 1 |
| `InProgress` | 2 |
| `Stalled` | 3 |
