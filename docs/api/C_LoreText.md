# C_LoreText

- **Present in:** Forever, Retail
- **Namespace:** `C_LoreText` (functions are called as `C_LoreText.Name(...)`)
- **Blizzard system name(s):** LoreText
- **Source file(s):** `LoreTextDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [RequestLoreTextForCampaignID](#c_loretextrequestloretextforcampaignid) | ✓ | ✓ | · | · | · |

### C_LoreText.RequestLoreTextForCampaignID

**Versions:** Forever, Retail `[FR---]`

```lua
C_LoreText.RequestLoreTextForCampaignID(campaignID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [LORE_TEXT_UPDATED_CAMPAIGN](#lore_text_updated_campaign) | ✓ | ✓ | · | · | · |

### LORE_TEXT_UPDATED_CAMPAIGN

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |
| `textEntries` | [`LoreTextEntry[]`](#loretextentry) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### LoreTextEntry

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `isHeader` | `bool` |  |
