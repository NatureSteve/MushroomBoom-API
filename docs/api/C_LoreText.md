# C_LoreText

- **Present in:** Retail
- **Namespace:** `C_LoreText` (functions are called as `C_LoreText.Name(...)`)
- **Blizzard system name(s):** LoreText
- **Source file(s):** `LoreTextDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [RequestLoreTextForCampaignID](#c_loretextrequestloretextforcampaignid) | ✓ | · | · | · |

### C_LoreText.RequestLoreTextForCampaignID

**Versions:** Retail `[R---]`

```lua
C_LoreText.RequestLoreTextForCampaignID(campaignID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [LORE_TEXT_UPDATED_CAMPAIGN](#lore_text_updated_campaign) | ✓ | · | · | · |

### LORE_TEXT_UPDATED_CAMPAIGN

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |
| `textEntries` | [`LoreTextEntry[]`](#loretextentry) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### LoreTextEntry

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `isHeader` | `bool` |  |
