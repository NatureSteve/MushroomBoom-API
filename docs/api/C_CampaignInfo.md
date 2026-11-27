# C_CampaignInfo

- **Present in:** Retail
- **Namespace:** `C_CampaignInfo` (functions are called as `C_CampaignInfo.Name(...)`)
- **Blizzard system name(s):** WarCampaign
- **Source file(s):** `WarCampaignDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetAvailableCampaigns](#c_campaigninfogetavailablecampaigns) | ✓ | · | · | · |
| [GetCampaignChapterInfo](#c_campaigninfogetcampaignchapterinfo) | ✓ | · | · | · |
| [GetCampaignID](#c_campaigninfogetcampaignid) | ✓ | · | · | · |
| [GetCampaignInfo](#c_campaigninfogetcampaigninfo) | ✓ | · | · | · |
| [GetChapterIDs](#c_campaigninfogetchapterids) | ✓ | · | · | · |
| [GetCurrentChapterID](#c_campaigninfogetcurrentchapterid) | ✓ | · | · | · |
| [GetFailureReason](#c_campaigninfogetfailurereason) | ✓ | · | · | · |
| [GetState](#c_campaigninfogetstate) | ✓ | · | · | · |
| [IsCampaignQuest](#c_campaigninfoiscampaignquest) | ✓ | · | · | · |
| [SortAsNormalQuest](#c_campaigninfosortasnormalquest) | ✓ | · | · | · |

### C_CampaignInfo.GetAvailableCampaigns

**Versions:** Retail `[R---]`

```lua
campaignIDs = C_CampaignInfo.GetAvailableCampaigns()
```

| Return | Type | Notes |
|---|---|---|
| `campaignIDs` | `number[]` |  |

### C_CampaignInfo.GetCampaignChapterInfo

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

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

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `rewardQuestID` | `number` |  |

### CampaignFailureReason

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `questID` | `number?` |  |
| `mapID` | `number?` |  |

### CampaignInfo

*Structure* · **Versions:** Retail `[R---]`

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

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `Invalid` | 0 |
| `Complete` | 1 |
| `InProgress` | 2 |
| `Stalled` | 3 |
