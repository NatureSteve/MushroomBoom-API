# WoW Forever docs checked against a client

Hand-written, 24 December 2026. The Forever docs come from published exports and dumps. This page records what a
real client file confirms. Source: `Wow.exe` from a local WoW Forever test client, **build 1.60.1 (71346)**, which
falls between the two builds the docs were generated from (71139 and 71619). The file was read first. Then a small
addon was run in the game, connected to a **private local server**, not to Blizzard's; see
[Tested in the game](#tested-in-the-game).

## Confirmed

- **Every name is there.** The names of all 6,906 Forever functions, 1,120 widget methods and 900 enumerations listed
  in this repo appear in the client, checked by the part after the last dot or colon. None is missing. That does not show that addons may call each one,
  because the client also contains names that only work on the login screen or in Blizzard's own code.
- **Signatures match.** The client has a usage line for 4,339 of the 6,340 functions and methods that Blizzard's export
  documents for Forever. In 4,265 of them the argument and return names are the same as in the export. Most of the rest
  only write a group as one item, such as `color` for `colorR, colorG, colorB`.

## Corrected or added

- **772 undocumented functions now have a first-party usage line.** Blizzard's export leaves these out, so the docs
  relied on wiki signatures. The line is in the *Source* column of [../globals/](../globals/INDEX.md), marked
  *Forever client*. 233 of them are listed in the client without a namespace and were matched by name, which the row says.
- **The wiki and client disagree on the number of arguments for 85 functions** whose full name is in the client.
  Often the wiki lists none at all. Examples where trusting the wiki would mislead:

  | Function | Client usage line | Difference |
  |---|---|---|
  | `SendMail` | `SendMail(target, subject, body[, replyMessageIndex])` | extra optional argument |
  | `UseAction` | `UseAction(slot, [, target] [, button] [, isKeyPress])` | second argument is a target, plus `isKeyPress` |
  | `GetAchievementNumCriteria` | `GetAchievementNumCriteria(achievementID [,countHidden])` | extra optional argument |
  | `SetBindingSpell` | `SetBindingSpell("KEY", "spellname"[, "context"])` | extra optional argument |
  | `GetSpecializationSpells` | `GetSpecializationSpells(specIndex[, isInspect[, isPet[, ignorePetOverrideSpec]]])` | extra optional argument |

- **`GetFunctionCPUUsage` takes arguments.** Blizzard's export lists none; the client says
  `GetFunctionCPUUsage(function[, includeSubroutines])`.
- **Functions that return a list are now shown with `...`**, such as `children, ... = obj:GetChildren()`. The export
  had this detail, but the signature line made it look like one value.
- **Callback events are now marked.** Nine events in the docs have no name in the client, among them `MINIMAP_PING` and
  `TOOLTIP_SHOW_ITEM_COMPARISON`. Blizzard's export flags all nine as callback events, and where Blizzard's UI
  listens to them it uses `RegisterEventCallback`. The game test below shows what addons can do with them.

## Tested in the game

The test addon called 5,130 of the 7,013 Forever functions with no arguments: those that need an argument, and
those that only read something. It looked up the rest without calling them. The per-function results are in the generated
pages, marked *Addon test*, and in [../../data/client-probe.json](../../data/client-probe.json).

**Functions**

- **119 functions refused the addon:** 88 as *forbidden* and 31 as *blocked*. The call raises no Lua error. It returns
  nothing and the game fires `ADDON_ACTION_FORBIDDEN` or `ADDON_ACTION_BLOCKED`.
- **Forbidden** covers much of `C_Club`, `C_Discord`, `C_CharacterServices` and guild management (`C_GuildInfo.SetMOTD`,
  `SetNote`, `RemoveFromGuild`), and also `CopyToClipboard`, `LaunchURL`, `SetRaidTarget` and `PlaceRaidMarker`.
- **Blocked** covers actions such as `C_AuctionHouse.PostItem`, `PostCommodity`, `PlaceBid` and `CancelAuction`,
  `C_FriendList.SendWho` and `C_LFGList.Search`. The addon called them from a timer. They probably work from a click or
  key press, which is **unverified**.
- **A missing note does not mean a function is allowed.** Some functions check their arguments first and never reached the
  refusal, `CastSpellByName` and `UseAction` among them. Others weren't called at all.
- **The `HasRestrictions` flag in Blizzard's export is a good warning.** Of the 139 functions with it (or with
  `IsProtectedFunction`) that were called, 105 were refused. Only 14 refused functions lack it.
- **The lowercase `f` code is right.** All 78 functions that the docs mark as export-only are invisible to addons, and
  every function marked `F` is visible.
- **`C_Housing.GetMaxHouseLevel()` crashed the game** (access violation), seen once. It may be specific to this build or to
  the local server, so avoid calling it.

**Events**

- **Combat log events are closed to addons.** `COMBAT_LOG_EVENT` and `COMBAT_LOG_EVENT_UNFILTERED` are refused with both
  `RegisterEvent` and `RegisterEventCallback`. `COMBAT_LOG_APPLY_FILTER_SETTINGS` and
  `COMBAT_LOG_REFILTER_ENTRIES` are closed as well. `COMBAT_LOG_EVENT_INTERNAL_UNFILTERED` is an unknown event to
  `RegisterEvent`, and it wasn't tried with the other call.
- **`MINIMAP_PING` is closed too.** `RegisterEvent` calls it an unknown event and `RegisterEventCallback` is refused.
- **`TOOLTIP_SHOW_ITEM_COMPARISON` and the `CLASS_TALENTS_SWITCH_TO_...` events** work only with `RegisterEventCallback`.
- **Also refused:** `TUTORIAL_COMBAT_EVENT`, `UNIT_PING_PIN_ADDED` and `UNIT_PING_PIN_REMOVED`.
- The other 1,801 events, and `ENCOUNTER_STATE_CHANGED`, registered normally.

**Secret values**

- **Your own health and power are secret even before combat:** `UnitHealth("player")`, `UnitPower("player")`, their
  `Percent` and `Missing` versions, absorbs, incoming heals and `UnitInRange`. `UnitHealthMax("player")` and
  `UnitPowerMax("player")` were readable, in combat too.
- **In combat** these become secret as well: `UnitArmor`, `UnitAttackPower`, `UnitAttackSpeed`, `UnitDamage`,
  `UnitDefenseSkill`, `UnitRangedAttackPower`, `UnitRangedDamage`, `UnitSpellHaste`, `UnitWeaponAttackPower` and
  `GetUnitSpeed`.
- **Auras:** in combat `C_UnitAuras.GetAuraSlots` raises an error for addons ("Auras cannot be accessed when secret").
- Only functions that take nothing but unit arguments were tested for this.

**Realm names**

- `GetRealmName()` and `GetNormalizedRealmName()` returned `""` and `GetRealmID()` returned `0`, as Blizzard's note says. This
  happened on a local server, which suggests that the client itself blanks them.

## Not settled

- **Scrambled GUIDs.** The IDs come from the server, and this copy was not connected to Blizzard's.
- **Anything about 1.60.2**, including `C_Navigation` being closed to addons and addon messages on `SAY` and `YELL`.
  This client is 1.60.1, where `C_Navigation.GetDistance`, `GetFrame` and `GetTargetState` could still be called and only
  `GetNearestPartyMemberToken` was refused.
- **Calls refused only in combat.** The combat pass recorded return values but not refusals.

## Repeating the check

After `tools/fetch_sources.sh`, run
`python3 -I tools/client_usage.py <Wow.exe> "<build>" /tmp/wow-sources .` and then the generator. The client is only
read. Its output, `data/client-usage.json`, is committed, so nobody needs the client to regenerate the docs.

For the game test, `python3 -I tools/client_probe/probe.py addon <folder>` writes the addon, and
`python3 -I tools/client_probe/probe.py import <APIProbe.lua> .` turns its saved results into `data/client-probe.json`. The
notes at the top of that file explain how to run it. Use it only on a local test server.
