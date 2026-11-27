# Global functions: B

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `BankButtonIDToInvSlotID` | · | · | ✓ | ✓ | ✓ | `return BankButtonIDToInvSlotID(self:GetID(),self.isBag)` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/BankFrame.lua:6`) · [wiki](https://warcraft.wiki.gg/wiki/API_BankButtonIDToInvSlotID) |
| `BattlefieldMgrEntryInviteResponse` | ✓ | ✓ | · | · | · | `BattlefieldMgrEntryInviteResponse(queueId, accept)` | [wiki](https://warcraft.wiki.gg/wiki/API_BattlefieldMgrEntryInviteResponse) |
| `BattlefieldMgrExitRequest` | ✓ | ✓ | · | · | · | `BattlefieldMgrExitRequest(queueId)` | [wiki](https://warcraft.wiki.gg/wiki/API_BattlefieldMgrExitRequest) |
| `BattlefieldMgrQueueInviteResponse` | ✓ | ✓ | · | · | · | `BattlefieldMgrQueueInviteResponse(queueId, accept)` | [wiki](https://warcraft.wiki.gg/wiki/API_BattlefieldMgrQueueInviteResponse) |
| `BattlefieldMgrQueueRequest` | ✓ | ✓ | · | · | · | `BattlefieldMgrQueueRequest()` | [wiki](https://warcraft.wiki.gg/wiki/API_BattlefieldMgrQueueRequest) |
| `BeginTrade` | ✓ | ✓ | ✓ | ✓ | ✓ | `BeginTrade()` | [Blizzard docs](../api/PlayerScript.md#begintrade) |
| `BNAcceptFriendInvite` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNAcceptFriendInvite(ID)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNAcceptFriendInvite) |
| `BNCheckBattleTagInviteToGuildMember` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNCheckBattleTagInviteToGuildMember(fullname)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNCheckBattleTagInviteToGuildMember) |
| `BNCheckBattleTagInviteToUnit` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNCheckBattleTagInviteToUnit(unit)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNCheckBattleTagInviteToUnit) |
| `BNConnected` | ✓ | ✓ | ✓ | ✓ | ✓ | `connected = BNConnected()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNConnected) |
| `BNDeclineFriendInvite` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNDeclineFriendInvite(ID)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNDeclineFriendInvite) |
| `BNFeaturesEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNFeaturesEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNFeaturesEnabled) |
| `BNFeaturesEnabledAndConnected` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNFeaturesEnabledAndConnected()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNFeaturesEnabledAndConnected) |
| `BNGetBlockedInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNGetBlockedInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetBlockedInfo) |
| `BNGetDisplayName` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNGetDisplayName(bnetIdAccount)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetDisplayName) |
| `BNGetFOFInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `friendID, accountName, isMutual = BNGetFOFInfo(mutual, nonMutual, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetFOFInfo) |
| `BNGetFriendGameAccountInfo` | · | · | ✓ | ✓ | ✓ | `local hasFocus, characterName, client, realmName, realmID, faction, race, class, _, zoneName, level, gameText, _, _, _, _, _, _, _, _, wowProjectID = BNGetFriendGameAccountInfo(self.id, i);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:1775`) · [wiki](https://warcraft.wiki.gg/wiki/API_BNGetFriendGameAccountInfo) |
| `BNGetFriendIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `index = BNGetFriendIndex(presenceID)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetFriendIndex) |
| `BNGetFriendInfo` | · | · | ✓ | ✓ | ✓ | `bnetIDAccount, accountName, battleTag, isBattleTag, _characterName, bnetIDGameAccount, _client, isOnline, lastOnline, isAFK, isDND, broadcastText, noteText, isFriend, broadcastTime = BNGetFriendInfo(self.id);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:1676`) · [wiki](https://warcraft.wiki.gg/wiki/API_BNGetFriendInfo) |
| `BNGetFriendInfoByID` | · | · | ✓ | ✓ | ✓ | `local bnetIDAccount, accountName, battleTag, isBattleTag, characterName, bnetIDGameAccount, client, isOnline, lastOnline, isAFK, isDND, messageText = BNGetFriendInfoByID(toastData);` | inferred from Blizzard UI (Era `Blizzard_BNet/Classic/BNet.lua:239`) · [wiki](https://warcraft.wiki.gg/wiki/API_BNGetFriendInfoByID) |
| `BNGetFriendInviteInfo` | · | · | ✓ | ✓ | ✓ | `inviteID, accountName, isBattleTag, message, sentTime = BNGetFriendInviteInfo(inviteIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetFriendInviteInfo) |
| `BNGetGameAccountInfo` | · | · | ✓ | ✓ | ✓ | `local hasFocus, characterName, client, realmName, realmID, faction, race, class, _, zoneName, level, gameText, _, _, _, _, _, _, _, _, wowProjectID, realmDisplayName = BNGetGameAccountInfo(bnetIDGameAccount);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:1686`) · [wiki](https://warcraft.wiki.gg/wiki/API_BNGetGameAccountInfo) |
| `BNGetGameAccountInfoByGUID` | · | · | ✓ | ✓ | ✓ | `local hasFocus, characterName, client, realmName, realmID, faction, race, class, _, zoneName, level, gameText, broadcast, broadcastTime, online, bnetIDGameAccount, bnetIDAccount = BNGetGameAccountInfoByGUID(guid);` | inferred from Blizzard UI (Era `Blizzard_UIParent/Cata/UIParent.lua:1854`) · [wiki](https://warcraft.wiki.gg/wiki/API_BNGetGameAccountInfoByGUID) |
| `BNGetInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `presenceID, battleTag, toonID, currentBroadcast, bnetAFK, bnetDND, isRIDEnabled = BNGetInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetInfo) |
| `BNGetNumBlocked` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNGetNumBlocked()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetNumBlocked) |
| `BNGetNumFOF` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNGetNumFOF(ID, mutual, non)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetNumFOF) |
| `BNGetNumFriendGameAccounts` | · | · | ✓ | ✓ | ✓ | `numGameAccounts = BNGetNumFriendGameAccounts(self.id);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:1734`) · [wiki](https://warcraft.wiki.gg/wiki/API_BNGetNumFriendGameAccounts) |
| `BNGetNumFriendInvites` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNGetNumFriendInvites()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetNumFriendInvites) |
| `BNGetNumFriends` | ✓ | ✓ | ✓ | ✓ | ✓ | `numBNetTotal, numBNetOnline, numBNetFavorite, numBNetFavoriteOnline = BNGetNumFriends()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetNumFriends) |
| `BNGetSelectedBlock` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNGetSelectedBlock()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetSelectedBlock) |
| `BNGetSelectedFriend` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNGetSelectedFriend()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNGetSelectedFriend) |
| `BNIsBlocked` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNIsBlocked(ID)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNIsBlocked) |
| `BNIsFriend` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNIsFriend(presenceID)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNIsFriend) |
| `BNIsSelf` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNIsSelf(presenceID)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNIsSelf) |
| `BNRemoveFriend` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNRemoveFriend(ID)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNRemoveFriend) |
| `BNRequestFOFInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNRequestFOFInfo(bnetIDAccount)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNRequestFOFInfo) |
| `BNRequestInviteFriend` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNRequestInviteFriend(presenceID, tank, heal, dps)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNRequestInviteFriend) |
| `BNSendFriendInvite` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNSendFriendInvite(text, noteText)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNSendFriendInvite) |
| `BNSendFriendInviteByID` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNSendFriendInviteByID(ID, noteText)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNSendFriendInviteByID) |
| `BNSendVerifiedBattleTagInvite` | · | · | ✓ | ✓ | ✓ | `BNSendVerifiedBattleTagInvite()` | [wiki](https://warcraft.wiki.gg/wiki/API_BNSendVerifiedBattleTagInvite) |
| `BNSetBlocked` | · | ✓ | ✓ | ✓ | ✓ | `BNSetBlocked(ID, bool)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNSetBlocked) |
| `BNSetFriendFavoriteFlag` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNSetFriendFavoriteFlag(id, isFavorite)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNSetFriendFavoriteFlag) |
| `BNSetFriendNote` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNSetFriendNote(bnetIDAccount, noteText)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNSetFriendNote) |
| `BNSetSelectedBlock` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNSetSelectedBlock(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNSetSelectedBlock) |
| `BNSetSelectedFriend` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNSetSelectedFriend(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNSetSelectedFriend) |
| `BNSummonFriendByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNSummonFriendByIndex(id)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNSummonFriendByIndex) |
| `BNTokenFindName` | ✓ | ✓ | ✓ | ✓ | ✓ | `BNTokenFindName(target)` | [wiki](https://warcraft.wiki.gg/wiki/API_BNTokenFindName) |
| `BreakUpLargeNumbers` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = BreakUpLargeNumbers(largeNumber, natural)` | [Blizzard docs](../api/Localization.md#breakuplargenumbers) |
| `BuyArenaCharter` | · | · | ✓ | ✓ | ✓ | `BuyArenaCharter(ArenaRegistrarPurchaseFrame.id, ArenaRegistrarFrameEditBox:GetText());` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/ArenaRegistrarFrame.lua:220`) · [wiki](https://warcraft.wiki.gg/wiki/API_BuyArenaCharter) |
| `BuybackItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `BuybackItem(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_BuybackItem) |
| `BuyGuildBankTab` | ✓ | ✓ | ✓ | ✓ | ✓ | `BuyGuildBankTab()` | [wiki](https://warcraft.wiki.gg/wiki/API_BuyGuildBankTab) |
| `BuyGuildCharter` | ✓ | ✓ | ✓ | ✓ | ✓ | `BuyGuildCharter(guildName)` | [wiki](https://warcraft.wiki.gg/wiki/API_BuyGuildCharter) |
| `BuyMerchantItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `BuyMerchantItem(index, quantity?)` | [wiki](https://warcraft.wiki.gg/wiki/API_BuyMerchantItem) |
| `BuyStableSlot` | · | · | ✓ | ✓ | ✓ | `BuyStableSlot();` | inferred from Blizzard UI (Era `Blizzard_StaticPopup_Game/GameDialogDefs.lua:2542`) · [wiki](https://warcraft.wiki.gg/wiki/API_BuyStableSlot) |
| `BuyTrainerService` | ✓ | ✓ | ✓ | ✓ | ✓ | `BuyTrainerService(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_BuyTrainerService) |
