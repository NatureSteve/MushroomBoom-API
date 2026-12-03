# Addon cookbook: WoW Forever and Classic

Hand-written notes for the kinds of addons this repo exists for: auction house scanning, combat log and
healing meters, disenchanting and mail, world objects (soft interact, loot sparkles), and sounds. **WoW Forever is the primary target**; the Classic clients
are covered alongside. Everything else in `docs/` is generated; this file is not.

How to read the markers:

- `[FRETM]` style codes come from the generated data (`data/lookup.tsv`): F = WoW Forever, R = Retail, E = Classic Era,
  T = Anniversary/TBC client, M = MoP Classic; `-` = not in that client, lowercase = only in Blizzard's export.
- **Unverified** means the detail is from memory, not from Blizzard's export, the client dumps, Blizzard's UI
  code or Wowpedia. Details marked *Wowpedia* come from the May 2026 Wowpedia dump (most pages last edited
  2022–2023), so they may predate the newest patches.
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
| `CanSendAuctionQuery()` | `[--ETM]` | Returns `canQuery, canQueryAll` (Wowpedia). A normal query needs a short delay (under a second) after the last one; a getAll query is allowed about once every 15 minutes. |
| `QueryAuctionItems(text, minLevel, maxLevel, page, usable, rarity, getAll, exactMatch, filterData)` | `[--ETM]` | Argument order as Blizzard's own Classic AuctionUI calls it. `getAll = true` returns the whole house in one go, but only about once every 15 minutes. |
| `GetNumAuctionItems("list")` | `[--ETM]` | Returns `numBatchAuctions, totalAuctions`. `"owner"` and `"bidder"` are the other list types. |
| `GetAuctionItemInfo("list", i)` | `[--ETM]` | Returns name, texture, count, quality, canUse, level, levelColHeader, minBid, minIncrement, buyoutPrice, bidAmount, highBidder, bidderFullName, owner, ownerFullName, saleStatus, itemID (order as Blizzard's Classic AuctionUI reads it), then `hasAllInfo`. All 18 names are exactly how Blizzard's Classic AuctionUI reads the `"list"` rows (`Blizzard_AuctionUI.lua:977`, Era), and it re-reads a row when `hasAllInfo` is false. |
| `GetAuctionItemLink("list", i)` | `[--ETM]` | Item link for the row. |
| `SortAuctionItems`, `SortAuctionClearSort` | `[--ETM]` | Server-side sort. |
| `PlaceAuctionBid("list", i, copper)` | `[--ETM]` | Buying needs a hardware event (a click). |
| `PostAuction` / `StartAuction` | `[--ETM]` | Posting; also needs a hardware event. |

Events: `AUCTION_HOUSE_SHOW`, `AUCTION_HOUSE_CLOSED`, `AUCTION_ITEM_LIST_UPDATE` (`[--ETM]`: fires when the
current page, or a getAll result, is ready). Wiki: <https://warcraft.wiki.gg/wiki/API_QueryAuctionItems>.

Scanning pattern: on `AUCTION_HOUSE_SHOW`, poll `CanSendAuctionQuery()`, send a page query,
wait for `AUCTION_ITEM_LIST_UPDATE`, read rows, then request the next page. For a getAll scan, rows may arrive
without names (`hasAllInfo == false`); read them in chunks across frames. Wowpedia warns that getAll can
disconnect players on slow connections, and that search text over 63 bytes can disconnect too.
[Wowpedia notes for QueryAuctionItems](../wowpedia/Q.md#queryauctionitems).

Outside the game, the Battle.net API has Classic auction endpoints for each realm, refreshed about hourly; see
[../battlenet/classic-game-data-apis.md](../battlenet/classic-game-data-apis.md).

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
  `SPELL_ABSORBED`, which fires *in addition* to the `SWING_MISSED`/`SPELL_MISSED` with missType `ABSORB`.
  After the 11 base values it carries `[spellID, spellName, spellSchool]` (only when it replaces a
  `SPELL_DAMAGE`), then `casterGUID, casterName, casterFlags, casterRaidFlags, absorbSpellId, absorbSpellName,
  absorbSpellSchool, amount, critical`. Credit `amount` to the caster (the shield owner) for a healing meter.
  (Wowpedia COMBAT_LOG_EVENT page, 2023; not checked separately for Era.)
- In Classic Era, `spellId` is `0` in combat log events (Wowpedia, 2023: "Spell IDs are always 0 on vanilla");
  match on `spellName` there. This may have changed in later 1.15 patches, so check once in game.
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

## World objects, soft interact and loot sparkles

Addons cannot draw on world objects, read their screen position, or list the objects near the player.
Nameplates are the only frames that follow things in the world, and game objects get one only as the
**soft interact target** (the object the Interact Key would use). Facts below come from Forever's CVar dump
(Ketho/BlizzardInterfaceResources `Resources/CVars.lua`) and Blizzard's Forever UI code.

- API: unit token `softinteract`, `UnitIsGameObject(unit)`, `UnitIsInteractable(unit)`,
  `PLAYER_SOFT_INTERACT_CHANGED (oldTarget, newTarget)`, `NAME_PLATE_UNIT_ADDED/REMOVED`,
  `C_NamePlate.GetNamePlateForUnit(unit)`, `SetUnitCursorTexture(texture, unit, style, includeLowPriority)`:
  all `[FRETM]`.
- CVars (Forever defaults): `SoftTargetInteract` 1 (0 off, 1 gamepad, 2 keyboard/mouse, 3 both;
  `Enum.SoftTargetEnableFlags`; Blizzard's "Enable Interact Key" sets 3), `SoftTargetNameplateInteract` 0
  ("Always show nameplates for soft interact target"), `SoftTargetInteractRange` 10, `SoftTargetInteractArc` 0
  (0 straight ahead, 1 front arc, 2 anywhere in the targeting area). `SoftTargetInteract` and
  `SoftTargetInteractRange` are flagged **secure**: change them outside combat.
- With `SoftTargetInteract` including 2 and `SoftTargetNameplateInteract` 1, the interact target gets a
  nameplate and `UnitIsGameObject(nameplateToken)` is true for objects. Blizzard's Forever nameplates hide
  the health bar and level for game objects (`Blizzard_NamePlateHealthBar.lua`,
  `Camelot/Blizzard_NamePlateLevelFrame.lua`). Only one soft interact target exists at a time.
- Native loot sparkles: `outlineModeShowLootEffectWhenDisabled` (Forever default 0): "When Outline Mode is
  disabled, replace passive outlines with loot sparkles". Forever hides the Outline Mode option (empty
  `InterfaceOverrides.RegisterOutlineSettings` in `Camelot/InterfaceOverrides.lua`) and `Outline` defaults
  to 0. Which objects this covers in Forever is **unverified** (passive outlines are documented for quest
  objectives). It is the only CVar in the Forever dump that controls the loot effect, and addons cannot
  create world effects themselves. Reported by Forever loot-sparkle addons, **unverified**: it covers quest
  objectives and quest givers but not chests, herbs or ore; graphics presets reset it; turning it off needs a
  client restart.
- More CVars for object nameplates (Forever defaults): `SoftTargetIconGameObject` 0 ("Show icon for soft
  interact game objects"; reported as needed before objects get a nameplate, **unverified**),
  `SoftTargetInteractOnlyInRange` 0, `nameplateGameObjectMaxDistance` 30 (flagged secure).
  `UnitIsInInteractRange(unit)` `[F----]` tells "out of reach" from "can't use".
  [MushroomBoom-Loot](https://github.com/NatureSteve/MushroomBoom-Loot) uses the sparkle CVar for quest
  objects, and for herbs, ore and chests draws a sparkle on the interact target's nameplate with the
  nameplate's own content hidden.
- Sparkle-like atlases in Forever's atlas list: `OBJFX_StarBurst`, `OBJFX_Glow`, `AftLevelup-WhiteStarBurst`,
  `bonusobjectives-bar-starburst`.

## Mail

`[FRETM]` for all of these (signatures from the wiki annotations; see [../globals/G.md](../globals/G.md) etc.):

- `CheckInbox()`, then wait for `MAIL_INBOX_UPDATE`.
- `GetInboxNumItems()` returns `numItems, totalItems` (the inbox shows 50 at a time).
- `GetInboxHeaderInfo(index)` returns `packageIcon, stationeryIcon, sender, subject, money, CODAmount, daysLeft,
  hasItem, wasRead, wasReturned, textCreated, canReply, isGM`.
- `GetInboxItem(index, attachIndex)`, `GetInboxItemLink(index, attachIndex)`, `TakeInboxItem(index, attachIndex)`,
  `TakeInboxMoney(index)`, `AutoLootMailItem(index)`.
- Sending: `ClickSendMailItemButton(i)` / `SetSendMailMoney(copper)` / `SendMail(recipient, subject, body)`.
  `TakeInboxItem` only sends a request to the server and returns nothing; it can fail (bags full, unique
  item...), so check afterwards (Wowpedia). Taking items quickly in a loop fails; wait for `MAIL_INBOX_UPDATE`
  or `MAIL_SUCCESS` between actions (that timing is unverified).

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
