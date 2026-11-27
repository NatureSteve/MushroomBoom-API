# Addon cookbook: WoW Forever and Classic

Hand-written notes for the kinds of addons this repo exists for: auction house scanning, combat log and
healing meters, disenchanting and mail, and sounds. **WoW Forever is the primary target**; the Classic clients
are covered alongside. Everything else in `docs/` is generated; this file is not.

How to read the markers:

- `[FRETM]` style codes come from the generated data (`data/lookup.tsv`): F = WoW Forever, R = Retail, E = Classic Era,
  T = Anniversary/TBC client, M = MoP Classic; `-` = not in that client, lowercase = only in Blizzard's export.
- **Unverified** means the detail is from memory or the wiki, not from Blizzard's export or the client dumps.
  Check the linked wiki page or test in game before depending on it.

## WoW Forever in one paragraph

From the client dump (build 1.60.1, `GetBuildInfo()` interface number 16001): Forever runs the **modern
Mainline client** (TOC family `Mainline`, game `Camelot`, `WOW_PROJECT_ID == WOW_PROJECT_CAMELOT` (18)) with
Classic-level content (`LE_EXPANSION_LEVEL_CURRENT == LE_EXPANSION_CLASSIC`). So for addon code it behaves
like **Retail, not like Classic Era**:

- Auction house: the modern `C_AuctionHouse` API (`C_AuctionHouse.SendBrowseQuery` and friends are `[FRetM]`);
  the legacy `QueryAuctionItems` / `GetAuctionItemInfo` family is **not** in Forever (`[--ETM]`).
- Combat log: `COMBAT_LOG_EVENT_UNFILTERED` exists, but `C_CombatLog.GetCurrentEventInfo` (and so the
  `CombatLogGetCurrentEventInfo` alias) is **not** in the Forever client: Blizzard's deprecation file says those
  readers "have been relocated to the secure environment". Forever does have `C_DamageMeter`
  (`GetCombatSessionFromType`, `GetCombatSessionSourceFromID`, ...), the built-in meter's data. A healing meter
  for Forever likely has to be built on `C_DamageMeter` (unverified: read
  [../api/C_DamageMeter.md](../api/C_DamageMeter.md) and test).
- Secret values: Forever's API export carries the same `SecretArguments`/`SecretReturns` flags as Retail 12.x
  (about 4,000 of them), so values returned in combat may be "secret" and unusable for arithmetic (unverified how
  strictly Forever enforces it).
- Old global names (`GetItemInfo`, `GetSpellInfo`, `GetContainerItemInfo`) are gone; use `C_Item`, `C_Spell`,
  `C_Container`. Bags, mail, loot and sound functions below are all `[FRETM]`.

## Detecting the flavor at runtime

```lua
local isForever = WOW_PROJECT_ID == WOW_PROJECT_CAMELOT          -- WoW Forever (18), from the client dump
local isRetail  = WOW_PROJECT_ID == WOW_PROJECT_MAINLINE
local isEra     = WOW_PROJECT_ID == WOW_PROJECT_CLASSIC          -- 1.15.x Era, Hardcore, SoD
local isTBC     = WOW_PROJECT_ID == WOW_PROJECT_BURNING_CRUSADE_CLASSIC  -- 2.5.x (Anniversary)
local isMoP     = WOW_PROJECT_ID == WOW_PROJECT_MISTS_CLASSIC    -- 5.5.x
local _, _, _, tocVersion = GetBuildInfo()                       -- 16001, 11509, 20506, 50504, 120105 ...
```

The `## Interface:` line in a `.toc` must match the client: 16001 (Forever 1.60.1), 11509 (Era 1.15.9), 20506 (2.5.6), 50504 (5.5.4),
120105 (Retail 12.1.5). These numbers are the fourth return of `GetBuildInfo()` in the client dumps this repo was
built from. A `.toc` can list several, comma separated, or you can ship `MyAddon_Vanilla.toc`, `MyAddon_TBC.toc`,
`MyAddon_Mists.toc` and `MyAddon_Mainline.toc`; Blizzard's own UI uses the `_Vanilla`, `_TBC`, `_Mists`, `_Mainline` and `_Classic` suffixes, and `WOW_PROJECT_*` constants were checked in the UI source.

## Auction house scanning

**Forever and Retail use `C_AuctionHouse`** (browse queries, item keys, commodities); see
[../api/C_AuctionHouse.md](../api/C_AuctionHouse.md). The rest of this section is for the Classic clients.

The Classic clients (Era, TBC) still use the **legacy, page-based auction API**; MoP Classic has both. `C_AuctionHouse` is the
Retail (and MoP Classic) API; it appears in Blizzard's export for Era and TBC but is **not** present in those
clients (`[FRetM]`).

| Function | Availability | Notes |
|---|---|---|
| `CanSendAuctionQuery()` | `[--ETM]` | Returns `canQuery, canQueryAll` (unverified return names). Queries are throttled. |
| `QueryAuctionItems(text, minLevel, maxLevel, page, usable, rarity, getAll, exactMatch, filterData)` | `[--ETM]` | Argument order as Blizzard's own Classic AuctionUI calls it. `getAll = true` returns the whole house in one go, but only about once every 15 minutes. |
| `GetNumAuctionItems("list")` | `[--ETM]` | Returns `numBatchAuctions, totalAuctions`. `"owner"` and `"bidder"` are the other list types. |
| `GetAuctionItemInfo("list", i)` | `[--ETM]` | Returns name, texture, count, quality, canUse, level, levelColHeader, minBid, minIncrement, buyoutPrice, bidAmount, highBidder, bidderFullName, owner, ownerFullName, saleStatus, itemID (order as Blizzard's Classic AuctionUI reads it), then `hasAllInfo` (unverified). |
| `GetAuctionItemLink("list", i)` | `[--ETM]` | Item link for the row. |
| `SortAuctionItems`, `SortAuctionClearSort` | `[--ETM]` | Server-side sort. |
| `PlaceAuctionBid("list", i, copper)` | `[--ETM]` | Buying needs a hardware event (a click). |
| `PostAuction` / `StartAuction` | `[--ETM]` | Posting; also needs a hardware event. |

Events: `AUCTION_HOUSE_SHOW`, `AUCTION_HOUSE_CLOSED`, `AUCTION_ITEM_LIST_UPDATE` (`[--ETM]`: fires when the
current page, or a getAll result, is ready). Wiki: <https://warcraft.wiki.gg/wiki/API_QueryAuctionItems>.

Scanning pattern (unverified details): on `AUCTION_HOUSE_SHOW`, poll `CanSendAuctionQuery()`, send a page query,
wait for `AUCTION_ITEM_LIST_UPDATE`, read rows, then request the next page. For a getAll scan, rows may arrive
without names (`hasAllInfo == false`); read them in chunks across frames to avoid disconnects.

Outside the game, the Battle.net API has Classic auction endpoints for each realm, refreshed about hourly; see
[../battlenet/game-data-apis.md](../battlenet/game-data-apis.md).

## Combat log and healing meters

- Register `COMBAT_LOG_EVENT_UNFILTERED`. It has **no payload**; in the handler call
  `C_CombatLog.GetCurrentEventInfo()` in the Classic clients. The old name `CombatLogGetCurrentEventInfo()` is a
  Lua alias that only exists while the `loadDeprecationFallbacks` CVar is on (default `1`), see
  [../globals/deprecated-aliases.md](../globals/deprecated-aliases.md)). `C_CombatLog.GetCurrentEventInfo` is
  `[--ETM]`.
- The first eleven returns are always: `timestamp, subevent, hideCaster, sourceGUID, sourceName, sourceFlags,
  sourceRaidFlags, destGUID, destName, destFlags, destRaidFlags`. Then come subevent-specific values. Wiki:
  <https://warcraft.wiki.gg/wiki/COMBAT_LOG_EVENT>.
- Heals: `SPELL_HEAL` and `SPELL_PERIODIC_HEAL` continue with `spellId, spellName, spellSchool, amount,
  overhealing, absorbed, critical`. Effective healing is `amount - overhealing`. Absorbs show up as
  `SPELL_ABSORBED` (unverified for Era).
- **Unverified:** in Classic Era, `spellId` has historically been `0` in combat log events; match on `spellName`
  there.
- Ownership: test `sourceFlags` with `bit.band(flags, COMBATLOG_OBJECT_AFFILIATION_MINE) > 0`, or compare
  `sourceGUID` with `UnitGUID("player")`. For pets, map pet GUIDs to owners via `UnitGUID("pet")` and
  `UnitGUID("partypetN")`/`"raidpetN"`.
- **Forever and Retail 12.x** changed combat information access for addons (the "secret values" flags you see all over the
  Retail docs, and `C_CombatLog.GetCurrentEventInfo` is not in either client). Meters there are a different
  problem; see the Forever notes at the top and [../api/C_DamageMeter.md](../api/C_DamageMeter.md).

## Disenchanting, looting and bags

- Bags: use `C_Container` (`[FRETM]`): `GetContainerNumSlots(bag)`, `GetContainerItemInfo(bag, slot)` (returns a
  table), `GetContainerItemLink`, `UseContainerItem`, `PickupContainerItem`. The old global
  `GetContainerItemInfo` is gone from Era 1.15 (it is not in the client or in the deprecated aliases).
- Item data: `C_Item.GetItemInfo` (`[FRETM]`); the global `GetItemInfo` still works in Classic as a deprecated
  alias (`[--ETM]`). Item info can be uncached on first call; wait for `GET_ITEM_INFO_RECEIVED` or use
  `Item:CreateFromItemID(id):ContinueOnItemLoad(fn)`.
- Disenchant is a spell (ID 13262). Casting it, like any spell, is protected: it must come from a secure action
  button click (`SecureActionButtonTemplate` with `type = "spell"`, `spell = "Disenchant"` and a `target-item`
  or macro text such as `/cast Disenchant` + `/use bag slot`). `CastSpellByName` exists (`[FRETM]`) but is
  protected for addons.
- Loot: `LOOT_OPENED` (payload `autoLoot`), `GetNumLootItems()`, `GetLootSlotInfo(slot)`, `LootSlot(slot)`,
  `LOOT_CLOSED`.

## Mail

`[FRETM]` for all of these (signatures from the wiki annotations; see [../globals/G.md](../globals/G.md) etc.):

- `CheckInbox()`, then wait for `MAIL_INBOX_UPDATE`.
- `GetInboxNumItems()` returns `numItems, totalItems` (the inbox shows 50 at a time).
- `GetInboxHeaderInfo(index)` returns `packageIcon, stationeryIcon, sender, subject, money, CODAmount, daysLeft,
  hasItem, wasRead, wasReturned, textCreated, canReply, isGM`.
- `GetInboxItem(index, attachIndex)`, `GetInboxItemLink(index, attachIndex)`, `TakeInboxItem(index, attachIndex)`,
  `TakeInboxMoney(index)`, `AutoLootMailItem(index)`.
- Sending: `ClickSendMailItemButton(i)` / `SetSendMailMoney(copper)` / `SendMail(recipient, subject, body)`.
  Taking items quickly in a loop fails; wait for `MAIL_INBOX_UPDATE` or `MAIL_SUCCESS` between actions
  (unverified timing).

## Sounds

- `PlaySound(soundKitID, channel, forceNoDuplicates, runFinishCallback)` returns `willPlay, soundHandle`
  (`[FRETM]`). Use the `SOUNDKIT` table for IDs, for example `SOUNDKIT.AUCTION_WINDOW_OPEN` (used by Blizzard's Classic AuctionUI).
- `PlaySoundFile(fileIDOrPath, channel)` returns `willPlay, soundHandle` (`[FRETM]`). Paths inside your addon look
  like `"Interface\\AddOns\\MyAddon\\sounds\\ding.ogg"`. Channels: `"Master"`, `"SFX"`, `"Music"`, `"Ambience"`,
  `"Dialog"`.
- `StopSound(handle, fadeoutMs)`, `MuteSoundFile(fileID)`, `UnmuteSoundFile(fileID)` (`[FRETM]`),
  event `SOUNDKIT_FINISHED` (payload `soundHandle`).

## Saved variables, timers and comms

- `C_Timer.After(seconds, fn)` and `C_Timer.NewTicker(seconds, fn, iterations)` (`[FRETM]`).
- `C_AddOns.GetAddOnMetadata(name, field)` (`[FRETM]`); the old global `GetAddOnMetadata` is not in these clients.
- Addon messages: `C_ChatInfo.RegisterAddonMessagePrefix(prefix)` and
  `C_ChatInfo.SendAddonMessage(prefix, text, chatType, target)` (`[FRETM]`), received via `CHAT_MSG_ADDON`.
- SavedVariables are declared in the `.toc` (`## SavedVariables: MyAddonDB`) and are ready at `ADDON_LOADED`
  for your addon name.
