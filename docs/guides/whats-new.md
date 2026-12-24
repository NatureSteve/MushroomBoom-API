# What's new in the WoW APIs

Hand-written, last checked 24 December 2026. The full generated lists are in [../changes/](../changes/).

How each point was checked:

- **[build]** means it was read from Blizzard's API export or a client dump.
- **[notes]** means it comes from Blizzard's notes to addon authors as copied on Warcraft Wiki. It was not tested in
  game.

## Status

| Version | Live build | In testing |
|---|---|---|
| **WoW Forever** | 1.60.1 (71619) | 1.60.2 (71567); no release date found |
| Retail | 12.1.7 (71586) | 12.2.0 (71601); Blizzard is aiming for about 17 February 2027, [subject to change](https://www.wowhead.com/news/midnight-patch-12-2-delayed-to-ensure-polished-experience-breaking-eight-week-384222) |
| Classic Era | 1.15.9 (71313) | |
| Anniversary (TBC) | 2.5.6 (71321) | |
| MoP Classic | 5.5.4 (71317) | |

The three Classic clients have newer builds than in November, but Blizzard's API export for them is identical
**[build]**.

## WoW Forever, live now

No functions were added to or removed from the export between builds 71139 and 71619. What breaks addons is hotfixes to
what existing functions return:

- **Realm names and IDs are blank [notes], [confirmed in a 1.60.1 client](forever-client-check.md#tested-in-the-game).** Since the hotfix announced 19 November, functions that return a realm name
  or ID return `""` or `0`, including `GetRealmName`, `GetRealmID` and the `C_BattleNet` game account data. Saved data
  keyed `Name-Realm` stops matching. Forever characters have surnames, so
  [one addon author's fix](https://github.com/ryan-flan/DOINK/issues/11) is to key by full name and to treat `""` as
  unknown.
- **GUIDs no longer identify a server or layer [notes].** The server and spawn ID parts of creature, vehicle, pet and
  game object GUIDs are scrambled. They stay stable within a session, but don't save them or compare them between
  players. The NPC ID part is not among the scrambled parts.
- **Guild invites [notes].** `C_GuildInfo.Invite` can't be called by addons or macros.
- **Combat data [notes].** The `UNIT_COMBAT` amount, several `C_LossOfControl` results and the damage meter's
  `specIconID` are now secret values.
- **Navigation distance [build].** `C_Navigation.GetDistance` now returns nothing where player position is restricted.
- **Minimap [notes].** `Minimap:UpdateMouseoverAtPoint` does nothing.

## WoW Forever 1.60.2 (test build)

Full list: [forever-1.60.1-to-1.60.2-ptr.md](../changes/forever-1.60.1-to-1.60.2-ptr.md).

- **Navigation is closed to addons [build].** Six `C_Navigation` functions leave the addon environment: `GetDistance`,
  `GetFrame`, `GetNearestPartyMemberToken`, `GetTargetState`, `HasValidScreenPosition` and `WasClampedToScreen`.
  `NAVIGATION_FRAME_DESTROYED` is removed. Waypoint-arrow addons need another approach.
- **Quest distance [build].** `C_QuestLog.GetDistanceSqToQuest` returns nothing where player position is restricted,
  such as instances.
- **Addon messages.** `SendAddonMessage` works on `SAY` and `YELL` **[notes]**. The new
  `C_ChatInfo.IsSendableAddonMessageType` checks a chat type, and `CHAT_MSG_ADDON` gains a `senderGUID` **[build]**.
- **Names [build].** `UnitFullName` and `UnitNameUnmodified` become secret under the same conditions as `UnitName`.
- **Text functions [build].** Most `C_Intl` functions stop accepting secret values from addons.
- **Gamepad [notes].** The input code was rewritten and the `InputBindingManager` globals are gone.
- **Removed [build].** `C_Bank.ShouldUsePlayerBagsInBank` and `Minimap:UpdateMouseoverAtPoint`.
- **New [build].** Legacy reward track functions in `C_LegacySystem`, `C_PlayerInfo.IsUnitSelfFound`,
  `C_GameRules.IsHonorSystemEnabled`, `GetGameType`, `GetGameFamily`, and two auction errors (`SelfFound`,
  `NotAuctionable`).

## Retail 12.1.7, live now

Full list: [retail-12.1.5-to-12.1.7.md](../changes/retail-12.1.5-to-12.1.7.md). The interface number is 120107.

- **Closer to Forever [build].** 246 documented functions were added, many of them already in Forever.
- **Check your argument order [build].** `PARTY_INVITE_REQUEST` has a new `isCrossShard` argument. It comes after
  `isNativeRealm`, so later arguments shift by one.
- **Removed [build].** `AbandonSkill`, `BNSetBlocked`, `GetPetFoodTypes`, `C_PaperDollInfo.CanCursorCanGoInSlot`,
  `C_TransmogOutfitInfo.GetWeaponOptionsForSlot` and `SetViewedWeaponOptionForSlot`, and
  `C_CatalogShop.ConfirmHousingPurchase`.
- **GUIDs [notes].** Scrambled in the same way as Forever.
- **TOC files [notes].** Lines with variables such as `[Game]` or `[Family]` are skipped. Conditions such as
  `[AllowLoadGameType ...]` still work.
- **Restricted [notes].** Minimap mouseover text is secret, `C_VoiceChat.BeginLocalCapture` is forbidden, and most
  `C_Intl` functions reject secret values.

## Retail 12.2.0 (test build)

Full list: [retail-12.1.7-to-12.2.0-ptr.md](../changes/retail-12.1.7-to-12.2.0-ptr.md). This one can still change a lot.

- **Secret values get stricter.** Secret values now carry a marker for what they may be used for. In the first test
  builds a status bar could only be filled from a secret *quantity* (health, power, absorb, heal, stagger), so bars
  driven by secret aura stacks or cooldowns stop working in combat **[notes]**.
- **That system was already renamed [build].** Earlier test builds had `hassecrettag` and `secretwrapwithtag`. Build
  71601 has `hasallsecretcaps`, `hasanysecretcaps`, `secretwrapwithcaps` and a `SecretCapability` list (Scalar, Index,
  Format, Toggle, Color, Asset). Pages describing the older names, the wiki included when checked, are out of date.
- **Limits [notes].** At most 300 user addons load, and TOC metadata is capped at 16 KiB and 64 variables.
- **Removed.** `PetDefensiveMode` (use `PetDefensiveAssistMode`) and the `LUA_WARNING` event **[build]**.
- **New [build].** Showcase, guestbook, copy/paste and grouping functions for housing, `C_TrainingRoom`, spell dispel
  and mechanic lookups in `C_Spell`, read-only edit boxes, and effective-health helpers for heal prediction.

## Battle.net web APIs

- **WoW Forever data is available**, though Blizzard hasn't documented it as far as we found. Rulesets replace realms.
  See [the Forever section](../battlenet/README.md#wow-forever-community-findings-undocumented).
- **Send tokens in the header.** Since 30 September 2024 the APIs reject access tokens in the URL
  ([announcement](https://us.forums.blizzard.com/en/blizzard/t/upcoming-changes-to-battlenet%E2%80%99s-api-gateway/51561)).
- **Not rechecked:** Blizzard's developer portal can't be read from here, so the endpoint pages in this repo still date
  from the saved copies of November 2026.

## Sources

- API exports: [Gethe/wow-ui-source](https://github.com/Gethe/wow-ui-source). Client dumps:
  [Ketho/BlizzardInterfaceResources](https://github.com/Ketho/BlizzardInterfaceResources).
- Blizzard's notes, summarized from Warcraft Wiki (CC BY-SA 4.0):
  [1.60.1](https://warcraft.wiki.gg/wiki/Patch_1.60.1/API_changes),
  [1.60.2](https://warcraft.wiki.gg/wiki/Patch_1.60.2/API_changes),
  [12.1.7](https://warcraft.wiki.gg/wiki/Patch_12.1.7/API_changes),
  [12.2.0](https://warcraft.wiki.gg/wiki/Patch_12.2.0/API_changes).
