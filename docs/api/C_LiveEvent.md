# C_LiveEvent

- **Present in:** Forever, Retail
- **Namespace:** `C_LiveEvent` (functions are called as `C_LiveEvent.Name(...)`)
- **Blizzard system name(s):** LiveEvent
- **Source file(s):** `LiveEventDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [OnLiveEventBannerClicked](#c_liveeventonliveeventbannerclicked) | ◦ | ◦ | · | · | · |
| [OnLiveEventPopupClicked](#c_liveeventonliveeventpopupclicked) | ◦ | ◦ | · | · | · |

### C_LiveEvent.OnLiveEventBannerClicked

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
C_LiveEvent.OnLiveEventBannerClicked(timerunningSeasonID)
```

| Argument | Type | Notes |
|---|---|---|
| `timerunningSeasonID` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_LiveEvent.OnLiveEventPopupClicked

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
C_LiveEvent.OnLiveEventPopupClicked(timerunningSeasonID)
```

| Argument | Type | Notes |
|---|---|---|
| `timerunningSeasonID` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`
