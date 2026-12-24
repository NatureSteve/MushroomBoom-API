# Global functions: B

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `BankButtonIDToInvSlotID` | · | · | ✓ | ✓ | ✓ | `invSlot = BankButtonIDToInvSlotID(buttonID, isBag)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/B.md#bankbuttonidtoinvslotid) |
| `BattlefieldMgrEntryInviteResponse` | ✓ | ✓ | · | · | · | `BattlefieldMgrEntryInviteResponse(queueId, accept)` | [wiki](https://warcraft.wiki.gg/wiki/API_BattlefieldMgrEntryInviteResponse) |
| `BattlefieldMgrExitRequest` | ✓ | ✓ | · | · | · | `BattlefieldMgrExitRequest(queueId)` | [wiki](https://warcraft.wiki.gg/wiki/API_BattlefieldMgrExitRequest) |
| `BattlefieldMgrQueueInviteResponse` | ✓ | ✓ | · | · | · | `BattlefieldMgrQueueInviteResponse(queueId, accept)` | [wiki](https://warcraft.wiki.gg/wiki/API_BattlefieldMgrQueueInviteResponse) |
| `BattlefieldMgrQueueRequest` | ✓ | ✓ | · | · | · | `BattlefieldMgrQueueRequest()` | [wiki](https://warcraft.wiki.gg/wiki/API_BattlefieldMgrQueueRequest) |
| `BeginTrade` | ✓ | ✓ | ✓ | ✓ | ✓ | `BeginTrade()` | [Blizzard docs](../api/PlayerScript.md#begintrade) |
| `BNAcceptFriendInvite` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNAcceptFriendInvite(ID)` | Forever client 1.60.1 (71346): `BNAcceptFriendInvite(ID)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNAcceptFriendInvite) |
| `BNCheckBattleTagInviteToGuildMember` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNCheckBattleTagInviteToGuildMember(fullname)` | Forever client 1.60.1 (71346): `BNCheckBattleTagInviteToGuildMember("name")` · [wiki](https://warcraft.wiki.gg/wiki/API_BNCheckBattleTagInviteToGuildMember) |
| `BNCheckBattleTagInviteToUnit` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNCheckBattleTagInviteToUnit(unit)` | Forever client 1.60.1 (71346): `BNCheckBattleTagInviteToUnit("unit")` · [wiki](https://warcraft.wiki.gg/wiki/API_BNCheckBattleTagInviteToUnit) |
| `BNConnected` | ✓ | ✓ | ✓ | ✓ | ✓ | `connected = BNConnected()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNConnected) · [Wowpedia notes](../../docs/wowpedia/B.md#bnconnected) |
| `BNDeclineFriendInvite` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNDeclineFriendInvite(ID)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNDeclineFriendInvite) |
| `BNFeaturesEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNFeaturesEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNFeaturesEnabled) |
| `BNFeaturesEnabledAndConnected` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNFeaturesEnabledAndConnected()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNFeaturesEnabledAndConnected) |
| `BNGetBlockedInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNGetBlockedInfo(index)` | Forever client 1.60.1 (71346): `BNGetBlockedInfo(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNGetBlockedInfo) |
| `BNGetDisplayName` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNGetDisplayName(bnetIdAccount)` | Forever client 1.60.1 (71346): `BNGetDisplayName(bnetIdAccount)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNGetDisplayName) |
| `BNGetFOFInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `friendID, accountName, isMutual = BNGetFOFInfo(mutual, nonMutual, index)` | Forever client 1.60.1 (71346): `BNGetFOFInfo(mutual, non, index)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNGetFOFInfo) · [Wowpedia notes](../../docs/wowpedia/B.md#bngetfofinfo) |
| `BNGetFriendGameAccountInfo` | · | · | ✓ | ✓ | ✓ | `= BNGetFriendGameAccountInfo(friendIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/B.md#bngetfriendgameaccountinfo) |
| `BNGetFriendIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `index = BNGetFriendIndex(presenceID)` | Forever client 1.60.1 (71346): `BNGetFriendIndex(presenceID)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNGetFriendIndex) · [Wowpedia notes](../../docs/wowpedia/B.md#bngetfriendindex) |
| `BNGetFriendInfo` | · | · | ✓ | ✓ | ✓ | `= BNGetFriendInfo(friendIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/B.md#bngetfriendinfo) |
| `BNGetFriendInfoByID` | · | · | ✓ | ✓ | ✓ | `= BNGetFriendInfo(friendIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/B.md#bngetfriendinfobyid) |
| `BNGetFriendInviteInfo` | · | · | ✓ | ✓ | ✓ | `inviteID, accountName, isBattleTag, message, sentTime = BNGetFriendInviteInfo(inviteIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetFriendInviteInfo) · [Wowpedia notes](../../docs/wowpedia/B.md#bngetfriendinviteinfo) |
| `BNGetGameAccountInfo` | · | · | ✓ | ✓ | ✓ | `= BNGetFriendGameAccountInfo(friendIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/B.md#bngetgameaccountinfo) |
| `BNGetGameAccountInfoByGUID` | · | · | ✓ | ✓ | ✓ | `gameAccountInfo = C_BattleNet.GetFriendGameAccountInfo(friendIndex, accountIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/B.md#bngetgameaccountinfobyguid) |
| `BNGetInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `presenceID, battleTag, toonID, currentBroadcast, bnetAFK, bnetDND, isRIDEnabled = BNGetInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetInfo) · [Wowpedia notes](../../docs/wowpedia/B.md#bngetinfo) |
| `BNGetNumBlocked` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNGetNumBlocked()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetNumBlocked) |
| `BNGetNumFOF` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNGetNumFOF(ID, mutual, non)` | Forever client 1.60.1 (71346): `BNGetNumFOF(ID)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNGetNumFOF) |
| `BNGetNumFriendGameAccounts` | · | · | ✓ | ✓ | ✓ | `numGameAccounts = BNGetNumFriendGameAccounts(friendIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/B.md#bngetnumfriendgameaccounts) |
| `BNGetNumFriendInvites` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNGetNumFriendInvites()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetNumFriendInvites) |
| `BNGetNumFriends` | ✓ | ✓ | ✓ | ✓ | ✓ | `numBNetTotal, numBNetOnline, numBNetFavorite, numBNetFavoriteOnline = BNGetNumFriends()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetNumFriends) · [Wowpedia notes](../../docs/wowpedia/B.md#bngetnumfriends) |
| `BNGetSelectedBlock` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNGetSelectedBlock()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetSelectedBlock) |
| `BNGetSelectedFriend` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNGetSelectedFriend()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetSelectedFriend) |
| `BNIsBlocked` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNIsBlocked(ID)` | Forever client 1.60.1 (71346): `BNIsBlocked(ID)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNIsBlocked) |
| `BNIsFriend` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNIsFriend(presenceID)` | Forever client 1.60.1 (71346): `BNIsFriend(bnetIdAccount)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNIsFriend) |
| `BNIsSelf` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNIsSelf(presenceID)` | Forever client 1.60.1 (71346): `BNIsSelf(presenceID)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNIsSelf) |
| `BNRemoveFriend` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNRemoveFriend(ID)` | Forever client 1.60.1 (71346): `BNRemoveFriend(ID)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNRemoveFriend) |
| `BNRequestFOFInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNRequestFOFInfo(bnetIDAccount)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNRequestFOFInfo) |
| `BNRequestInviteFriend` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNRequestInviteFriend(presenceID, tank, heal, dps)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNRequestInviteFriend) |
| `BNSendFriendInvite` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNSendFriendInvite(text, noteText)` | Forever client 1.60.1 (71346): `BNSendFriendInvite(battletag/email)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNSendFriendInvite) |
| `BNSendFriendInviteByID` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNSendFriendInviteByID(ID, noteText)` | Forever client 1.60.1 (71346): `BNSendFriendInviteByID(ID)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNSendFriendInviteByID) |
| `BNSendVerifiedBattleTagInvite` | · | · | ✓ | ✓ | ✓ | `BNSendVerifiedBattleTagInvite()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNSendVerifiedBattleTagInvite) |
| `BNSetBlocked` | · | · | ✓ | ✓ | ✓ | `BNSetBlocked(ID, bool)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNSetBlocked) |
| `BNSetFriendFavoriteFlag` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNSetFriendFavoriteFlag(id, isFavorite)` | Forever client 1.60.1 (71346): `BNSetFriendFavoriteFlag(ID, bool)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNSetFriendFavoriteFlag) · [Wowpedia notes](../../docs/wowpedia/B.md#bnsetfriendfavoriteflag) |
| `BNSetFriendNote` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNSetFriendNote(bnetIDAccount, noteText)` | Forever client 1.60.1 (71346): `BNSetFriendNote(ID, noteText)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNSetFriendNote) · [Wowpedia notes](../../docs/wowpedia/B.md#bnsetfriendnote) |
| `BNSetSelectedBlock` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNSetSelectedBlock(index)` | Forever client 1.60.1 (71346): `BNSetSelectedBlock(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNSetSelectedBlock) |
| `BNSetSelectedFriend` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNSetSelectedFriend(index)` | Forever client 1.60.1 (71346): `BNSetSelectedFriend(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNSetSelectedFriend) |
| `BNSummonFriendByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNSummonFriendByIndex(id)` | Forever client 1.60.1 (71346): `BNSummonFriendByIndex(friendIndex)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNSummonFriendByIndex) |
| `BNTokenFindName` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNTokenFindName(target)` | Forever client 1.60.1 (71346): `BNTokenFindName(tokenstring)` · [wiki](https://warcraft.wiki.gg/wiki/API_BNTokenFindName) |
| `BreakUpLargeNumbers` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = BreakUpLargeNumbers(largeNumber, natural)` | [Blizzard docs](../api/Localization.md#breakuplargenumbers) |
| `BuyArenaCharter` | · | · | ✓ | ✓ | ✓ | `BuyArenaCharter(ArenaRegistrarPurchaseFrame.id, ArenaRegistrarFrameEditBox:GetText());` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/ArenaRegistrarFrame.lua:220`) · [wiki](https://warcraft.wiki.gg/wiki/API_BuyArenaCharter) |
| `BuybackItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `BuybackItem(slot)` | Forever client 1.60.1 (71346): `BuybackItem(slot)` · [wiki](https://warcraft.wiki.gg/wiki/API_BuybackItem) · [Wowpedia notes](../../docs/wowpedia/B.md#buybackitem) |
| `BuyGuildBankTab` | ✓ | ✓ | ✓ | ✓ | ✓ | `BuyGuildBankTab()` | [wiki](https://warcraft.wiki.gg/wiki/API_BuyGuildBankTab) |
| `BuyGuildCharter` | ✓ | ✓ | ✓ | ✓ | ✓ | `BuyGuildCharter(guildName)` | Forever client 1.60.1 (71346): `BuyGuildCharter(guildName)` · [wiki](https://warcraft.wiki.gg/wiki/API_BuyGuildCharter) · [Wowpedia notes](../../docs/wowpedia/B.md#buyguildcharter) |
| `BuyMerchantItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `BuyMerchantItem(index, quantity?)` | Forever client 1.60.1 (71346): `BuyMerchantItem(index [,quantity])` · [wiki](https://warcraft.wiki.gg/wiki/API_BuyMerchantItem) · [Wowpedia notes](../../docs/wowpedia/B.md#buymerchantitem) |
| `BuyStableSlot` | · | · | ✓ | ✓ | ✓ | `BuyStableSlot()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/B.md#buystableslot) |
| `BuyTrainerService` | ✓ | ✓ | ✓ | ✓ | ✓ | `BuyTrainerService(index)` | Forever client 1.60.1 (71346): `BuyTrainerService(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_BuyTrainerService) · [Wowpedia notes](../../docs/wowpedia/B.md#buytrainerservice) |
