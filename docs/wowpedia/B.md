# Wowpedia notes: B

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## BankButtonIDToInvSlotID

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Maps a BankButtonID to InventorySlotID.

```lua
invSlot = BankButtonIDToInvSlotID(buttonID, isBag)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/BankFrame.lua:6`):

```lua
return BankButtonIDToInvSlotID(self:GetID(),self.isBag)
```

**Arguments**

- **buttonID**: `number` - bank item/bag ID.

- **isBag**: 1 if buttonID is a bag, nil otherwise.  Same result as ContainerIDToInventoryID, except this one only works for bank bags and is more awkward to use.

**Returns**

- **invSlot**: An inventory slot ID that can be used in other inventory functions

## BindEnchant

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-06-09

Confirms that enchanting an item will make it soulbound.

```lua
BindEnchant()
```

## BNConnected

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the WoW Client is connected to Battle.net.

```lua
connected = BNConnected()
```

Blizzard UI call (Forever, `Blizzard_SocialUI/Mainline/SocialUITemplates.lua:292`):

```lua
local isConnectedToBattleNet = BNConnected();
```

**Returns**

- **connected**: `boolean` - true if connected, false if not

## BNGetFOFInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns info for the specified friend of a Battle.net friend.

```lua
friendID, accountName, isMutual = BNGetFOFInfo(mutual, nonMutual, index)
```

Blizzard UI call (Forever, `Blizzard_FriendsFrame/Mainline/FriendsFriendsFrame.lua:235`):

```lua
local friendID, accountName, isMutual = BNGetFOFInfo(showMutual, showPotential, index);
```

**Arguments**

- **mutual**: `boolean` - Should the list include mutual friends (I.e. people who you and the person referenced by presenceID are both friends with).
- **nonMutual**: `boolean` - Should the list include non-mutual friends.
- **index**: `number` - The index of the entry in the list to retrieve (1 to BNGetNumFOF(...))

**Returns**

- **friendID**: `number` - a unique numeric identifier for this friend for this session
- **accountName**: `string` - a Kstring representing the friend's name (As of 4.0)
- **isMutual**: `boolean` - true if this person is a direct friend of yours, false otherwise.

## BNGetFriendGameAccountInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-20

Returns information about the specified toon of a RealID friend.

```lua
= BNGetFriendGameAccountInfo(friendIndex)
= BNGetGameAccountInfo(bnetIDGameAccount)
= BNGetGameAccountInfoByGUID(guid)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:1775`):

```lua
local hasFocus, characterName, client, realmName, realmID, faction, race, class, _, zoneName, level, gameText, _, _, _, _, _, _, _, _, wowProjectID = BNGetFriendGameAccountInfo(self.id, i);
```

**Returns**

- **hasFocus**: `boolean` - Whether or not this toon is the one currently being displayed in Blizzard's FriendFrame.
- **characterName**: `string` - The name of the logged in toon/character.
- **client**: `string` - Either "WoW" (BNET_CLIENT_WOW), "S2" (BNET_CLIENT_S2), "WTCG" (BNET_CLIENT_WTCG), "App" (BNET_CLIENT_APP), "Hero" (BNET_CLIENT_HEROES), "Pro" (BNET_CLIENT_OVERWATCH), "CLNT" (BNET_CLIENT_CLNT), or "D3" (BNET_CLIENT_D3) for World of Warcraft, StarCraft 2, Hearthstone, BNet Application, Heroes of the Storm, Overwatch, another client, or Diablo 3.
- **realmName**: `string` - The name of the logged in realm.
- **realmID**: `number` - The ID for the logged in realm.
- **faction**: `string` - The faction name (i.e., "Alliance" or "Horde").
- **race**: `string` - The localized race name (e.g., "Blood Elf").
- **class**: `string` - The localized class name (e.g., "Death Knight").
- **guild**: `string` - Seems to return "" even if the player is in a guild.
- **zoneName**: `string` - The localized zone name (e.g., "The Undercity").
- **level**: `string` - The current level (e.g., "90").
- **gameText**: `string` - For WoW, returns "`zoneName` - `realmName`". For StarCraft 2 and Diablo 3, returns the location or activity the player is currently engaged in.
- **broadcastText**: `string` - The Battle.Net broadcast message.
- **broadcastTime**: `number` - The number of seconds elapsed since the current broadcast message was sent.
- **canSoR**: `boolean` - Whether or not this friend can receive a Scroll of Resurrection.
- **toonID**: `number` - A unique numeric identifier for the friend's character during this session.
- **bnetIDAccount**: `number`
- **isGameAFK**: `boolean`
- **isGameBusy**: `boolean`

**Patch changes**

Patch 6.2.4: API Changed from BNGetToonInfo to BNGetGameAccountInfo.
Patch 5.0.4: Returns changed: `faction` is now a string. `canSoR` and `toonID` added.

## BNGetFriendIndex

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

__NOTOC__
Returns the index in the friend frame of the given Battle.net friend.

```lua
index = BNGetFriendIndex(presenceID)
```

Blizzard UI call (Forever, `Blizzard_FriendsFrame/Camelot/FriendsFrame.lua:2264`):

```lua
local index = BNGetFriendIndex(bnetIDAccount);
```

**Arguments**

- **presenceID**: `number` - A unique numeric identifier for the friend's battle.net account during this session.

**Returns**

- **index**: `number` - The Battle.net friend's index on the friends list

**Patch changes**

Patch 6.2.4: Replaced `presenceID` with `bnetIDAccount`.

## BNGetFriendInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-10

Returns information about the specified RealID friend.

```lua
= BNGetFriendInfo(friendIndex)
= BNGetFriendInfoByID(bnetAccountID)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:131`):

```lua
local bnetIDAccount, accountName, battleTag, isBattleTag, characterName, bnetIDGameAccount, client, isOnline, lastOnline, isAFK, isDND, messageText, noteText, isRIDFriend, messageTime, canSoR, isReferAFriend, canSummonFriend = BNGetFriendInfo(id);
```

**Returns**

- **bnetAccountID**: `number` - A temporary ID for the friend's battle.net account during this session.
- **accountName**: `string` - An escape sequence (starting with |K) representing the friend's full name or BattleTag name.
- **battleTag**: `string` - A nickname and number that when combined, form a unique string that identifies the friend (e.g., "Nickname#0001").
- **isBattleTagPresence**: `boolean` - Whether or not the friend is known by their BattleTag.
- **characterName**: `string` - The name of the logged in character.
- **bnetIDGameAccount**: `number` - A unique numeric identifier for the friend's game account during this session.
- **client**: `string` - See BNET_CLIENT
- **isOnline**: `boolean` - Whether or not the friend is online.
- **lastOnline**: `number` - The number of seconds elapsed since this friend was last online (from the epoch date of January 1, 1970). Returns nil if currently online.
- **isAFK**: `boolean` - Whether or not the friend is flagged as Away.
- **isDND**: `boolean` - Whether or not the friend is flagged as Busy.
- **messageText**: `string` - The friend's Battle.Net broadcast message.
- **noteText**: `string` - The contents of the player's note about this friend.
- **isRIDFriend**: `boolean` - Returns true for RealID friends and false for BattleTag friends.
- **messageTime**: `number` - The number of seconds elapsed since the current broadcast message was sent.
- **canSoR**: `boolean` - Whether or not this friend can receive a Scroll of Resurrection.
- **isReferAFriend**: `boolean`
- **canSummonFriend**: `boolean`

**Patch changes**

Patch 6.2.4: Replaced `presenceID` and `presenceName` with `bnetIDAccount` and `accountName`.
Patch 5.0.4: Replaced `givenName` and `surname` with `presenceName`, `battleTag`, and `isBattleTagPresence`.

## BNGetFriendInfoByID

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-10

Returns information about the specified RealID friend.

```lua
= BNGetFriendInfo(friendIndex)
= BNGetFriendInfoByID(bnetAccountID)
```

Blizzard UI call (Era, `Blizzard_BNet/Classic/BNet.lua:239`):

```lua
local bnetIDAccount, accountName, battleTag, isBattleTag, characterName, bnetIDGameAccount, client, isOnline, lastOnline, isAFK, isDND, messageText = BNGetFriendInfoByID(toastData);
```

**Returns**

- **bnetAccountID**: `number` - A temporary ID for the friend's battle.net account during this session.
- **accountName**: `string` - An escape sequence (starting with |K) representing the friend's full name or BattleTag name.
- **battleTag**: `string` - A nickname and number that when combined, form a unique string that identifies the friend (e.g., "Nickname#0001").
- **isBattleTagPresence**: `boolean` - Whether or not the friend is known by their BattleTag.
- **characterName**: `string` - The name of the logged in character.
- **bnetIDGameAccount**: `number` - A unique numeric identifier for the friend's game account during this session.
- **client**: `string` - See BNET_CLIENT
- **isOnline**: `boolean` - Whether or not the friend is online.
- **lastOnline**: `number` - The number of seconds elapsed since this friend was last online (from the epoch date of January 1, 1970). Returns nil if currently online.
- **isAFK**: `boolean` - Whether or not the friend is flagged as Away.
- **isDND**: `boolean` - Whether or not the friend is flagged as Busy.
- **messageText**: `string` - The friend's Battle.Net broadcast message.
- **noteText**: `string` - The contents of the player's note about this friend.
- **isRIDFriend**: `boolean` - Returns true for RealID friends and false for BattleTag friends.
- **messageTime**: `number` - The number of seconds elapsed since the current broadcast message was sent.
- **canSoR**: `boolean` - Whether or not this friend can receive a Scroll of Resurrection.
- **isReferAFriend**: `boolean`
- **canSummonFriend**: `boolean`

**Patch changes**

Patch 6.2.4: Replaced `presenceID` and `presenceName` with `bnetIDAccount` and `accountName`.
Patch 5.0.4: Replaced `givenName` and `surname` with `presenceName`, `battleTag`, and `isBattleTagPresence`.

## BNGetFriendInviteInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns info for a Battle.net friend invite.

```lua
inviteID, accountName, isBattleTag, message, sentTime = BNGetFriendInviteInfo(inviteIndex)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:767`):

```lua
local inviteID, accountName, isBattleTag = BNGetFriendInviteInfo(i);
```

**Arguments**

- **inviteIndex**: `number` - Ranging from 1 to `BNGetNumFriendInvites()`

**Returns**

- **inviteID**: `number` - Also known as the presence id.
- **accountName**: `number` - Protected string for the friend account name, e.g. "|Kq4|k".
- **isBattleTag**: `boolean`
- **message**: `string?` - Appears to be always nil now.
- **sentTime**: `number` - The unix time when the invite was sent/received.

**Patch changes**

Patch 3.3.5: Added.

## BNGetGameAccountInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-20

Returns information about the specified toon of a RealID friend.

```lua
= BNGetFriendGameAccountInfo(friendIndex)
= BNGetGameAccountInfo(bnetIDGameAccount)
= BNGetGameAccountInfoByGUID(guid)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:1686`):

```lua
local hasFocus, characterName, client, realmName, realmID, faction, race, class, _, zoneName, level, gameText, _, _, _, _, _, _, _, _, wowProjectID, realmDisplayName = BNGetGameAccountInfo(bnetIDGameAccount);
```

**Returns**

- **hasFocus**: `boolean` - Whether or not this toon is the one currently being displayed in Blizzard's FriendFrame.
- **characterName**: `string` - The name of the logged in toon/character.
- **client**: `string` - Either "WoW" (BNET_CLIENT_WOW), "S2" (BNET_CLIENT_S2), "WTCG" (BNET_CLIENT_WTCG), "App" (BNET_CLIENT_APP), "Hero" (BNET_CLIENT_HEROES), "Pro" (BNET_CLIENT_OVERWATCH), "CLNT" (BNET_CLIENT_CLNT), or "D3" (BNET_CLIENT_D3) for World of Warcraft, StarCraft 2, Hearthstone, BNet Application, Heroes of the Storm, Overwatch, another client, or Diablo 3.
- **realmName**: `string` - The name of the logged in realm.
- **realmID**: `number` - The ID for the logged in realm.
- **faction**: `string` - The faction name (i.e., "Alliance" or "Horde").
- **race**: `string` - The localized race name (e.g., "Blood Elf").
- **class**: `string` - The localized class name (e.g., "Death Knight").
- **guild**: `string` - Seems to return "" even if the player is in a guild.
- **zoneName**: `string` - The localized zone name (e.g., "The Undercity").
- **level**: `string` - The current level (e.g., "90").
- **gameText**: `string` - For WoW, returns "`zoneName` - `realmName`". For StarCraft 2 and Diablo 3, returns the location or activity the player is currently engaged in.
- **broadcastText**: `string` - The Battle.Net broadcast message.
- **broadcastTime**: `number` - The number of seconds elapsed since the current broadcast message was sent.
- **canSoR**: `boolean` - Whether or not this friend can receive a Scroll of Resurrection.
- **toonID**: `number` - A unique numeric identifier for the friend's character during this session.
- **bnetIDAccount**: `number`
- **isGameAFK**: `boolean`
- **isGameBusy**: `boolean`

**Patch changes**

Patch 6.2.4: API Changed from BNGetToonInfo to BNGetGameAccountInfo.
Patch 5.0.4: Returns changed: `faction` is now a string. `canSoR` and `toonID` added.

## BNGetGameAccountInfoByGUID

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-21

Returns information on the game the Battle.net friend is playing.

```lua
gameAccountInfo = C_BattleNet.GetFriendGameAccountInfo(friendIndex, accountIndex)
= C_BattleNet.GetGameAccountInfoByID(id)
= C_BattleNet.GetGameAccountInfoByGUID(guid)
```

Blizzard UI call (Era, `Blizzard_UIParent/Cata/UIParent.lua:1854`):

```lua
local hasFocus, characterName, client, realmName, realmID, faction, race, class, _, zoneName, level, gameText, broadcast, broadcastTime, online, bnetIDGameAccount, bnetIDAccount = BNGetGameAccountInfoByGUID(guid);
```

**Returns**

[[Image:API_C_BattleNet.GetFriendGameAccountInfo.png|frame|right|[/spew](https://github.com/TekNoLogic/Spew) output]]
- **gameAccountInfo**: `BNetGameAccountInfo?`

**Patch changes**

Patch 8.2.5: Changed to `C_BattleNet.GetFriendGameAccountInfo` and `C_BattleNet.GetGameAccountInfoByID()`.[https://www.townlong-yak.com/framexml/8.2.5/Blizzard_Deprecated/Deprecated_8_2_5.lua#113]
Patch 6.2.4: Changed to `BNGetFriendGameAccountInfo()` and `BNGetGameAccountInfo()`.
Patch 3.3.5: Added as `BNGetFriendToonInfo()` and `BNGetToonInfo()`.

## BNGetInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the player's own Battle.net info.

```lua
presenceID, battleTag, toonID, currentBroadcast, bnetAFK, bnetDND, isRIDEnabled = BNGetInfo()
```

Blizzard UI call (Forever, `Blizzard_SocialUIShared/SocialUIUtil.lua:91`):

```lua
local _deprecatedPresenceID, _battleTag, _opaqueID, _broadcastText, isAFK, isBusy, _isRealIDEnabled, isAppearOffline = BNGetInfo();
```

**Returns**

- **presenceID**: `number?` - Your presenceID - appears to be always nil in 8.1.5
- **battleTag**: `string` - A nickname and number that when combined, form a unique string that identifies the friend (e.g., "Nickname#0001")
- **toonID**: `number` - Your toonID
- **currentBroadcast**: `string` - the current text in your broadcast box
- **bnetAFK**: `boolean` - true if you're flagged "Away"
- **bnetDND**: `boolean` - true if you're flagged "Busy"
- **isRIDEnabled**: `boolean`

## BNGetNumFriendGameAccounts

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the specified Battle.net friend's number of toons.

```lua
numGameAccounts = BNGetNumFriendGameAccounts(friendIndex)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:1734`):

```lua
numGameAccounts = BNGetNumFriendGameAccounts(self.id);
```

**Arguments**

- **friendIndex**: `number` - The Battle.net friend's index on the friendslist

**Returns**

- **numGameAccounts**: `number` - The number of accounts or 0 if friend is not online.

**Details**

This function returns the number of ACCOUNTS a player has that are identified with a given battletag ID rather than the number of characters on a given account.

**Patch changes**

Patch 6.2.4: Name changed from BNGetNumFriendToons.

## BNGetNumFriends

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the amount of (online) Battle.net friends.

```lua
numBNetTotal, numBNetOnline, numBNetFavorite, numBNetFavoriteOnline = BNGetNumFriends()
```

Blizzard UI call (Forever, `Blizzard_FriendsFrame/Camelot/FriendsFrame.lua:770`):

```lua
local numBNetTotal, numBNetOnline, numBNetFavorite, numBNetFavoriteOnline = BNGetNumFriends();
```

**Returns**

- **numBNetTotal**: `number` - amount of Battle.net friends on the friends list
- **numBNetOnline**: `number` - online Battle.net friends
- **numBNetFavorite**: `number` - favorite battle.net friends
- **numBNetFavoriteOnline**: `number` - favorite online battle.net friends

**Patch changes**

Patch 8.2.0: Added numBNetFavorite and numBNetFavoriteOnline. This fixes the friends list sorting.
Patch 3.3.5: Added.

## BNSendGameData

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Sends an addon comm message to a Battle.net friend.

```lua
BNSendGameData(presenceID, addonPrefix, message)
```

**Arguments**

- **presenceID**: `number` - A unique numeric identifier for the friend during this session. -- get it with `BNGetFriendInfo()`
- **addonPrefix**: `string` - <=16 bytes, cannot include a colon
- **message**: `string` - <=4078 bytes

On receive, will trigger event BN_CHAT_MSG_ADDON with arguments addonPrefix, message, "WHISPER", senderPresenceID

**Patch changes**

Patch 5.4.7: Added.

## BNSendWhisper

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Sends a whisper to Battle.net friends.

```lua
BNSendWhisper(bnetAccountID, message)
```

**Arguments**

- **bnetAccountID**: `number` - A unique numeric identifier for the friend during this session. You can get bnetAccountID from `C_BattleNet.GetFriendAccountInfo()`
- **message**: `string` - Message text. Must be less than 4096 bytes.

The recipient will receive a CHAT_MSG_BN_WHISPER event, and the sender will also get a mirrored response from the server as CHAT_MSG_BN_WHISPER_INFORM.

## BNSetCustomMessage

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Sends a broadcast message to your Real ID friends.

```lua
BNSetCustomMessage(text)
```

**Arguments**

- **text**: `string` - message to be broadcasted (max 127 chars)

**Details**

- Triggers `CHAT_MSG_BN_INLINE_TOAST_BROADCAST` (receiver)
- Triggers `CHAT_MSG_BN_INLINE_TOAST_BROADCAST_INFORM` (sender) <font color="#F6ADC6">"Your broadcast has been sent."</font>
- See `BNGetInfo()` for the current broadcast message.

## BNSetFriendFavoriteFlag

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Favorites a Battle.net friend.

```lua
BNSetFriendFavoriteFlag(id, isFavorite)
```

Blizzard UI call (Forever, `Blizzard_UnitPopup/Mainline/UnitPopupButtons.lua:35`):

```lua
BNSetFriendFavoriteFlag(bnetIDAccount, true);
```

**Arguments**

- **id**: `number` - account Id
- **isFavorite**: `boolean`

**Patch changes**

Patch 8.2.0: Added.

## BNSetFriendNote

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Sets the Friend Note for a specific Battle.Net friend.

```lua
BNSetFriendNote(bnetIDAccount, noteText)
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:1735`):

```lua
BNSetFriendNote(FriendsFrame.NotesID, dialog:GetEditBox():GetText());
```

**Arguments**

- **bnetIDAccount**: `number` - A unique numeric identifier for the friend's battle.net account during this session.
- **noteText**: `string` - The text you wish to set as the battle.net friend's new note.

## BuybackItem

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Buys back an item from the merchant.

```lua
BuybackItem(slot)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/MerchantFrame.lua:709`):

```lua
BuybackItem(self:GetID());
```

**Arguments**

- **slot**: `number` - the slot from topleft to bottomright of the Merchant Buyback window.

**Details**

<pre>Merchant Buyback

 (1)  (2)
 (3)  (4)
 (5)  (6)
 (7)  (8)
 (9) (10)
(11) (12)
                [x Gold,x Silver,x Copper]

[Merchant Tab]  [Buyback Tab]</pre>

## BuyGuildCharter

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

__NOTOC__
Purchases a Guild Charter.

```lua
BuyGuildCharter(guildName)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/GuildRegistrarFrame.lua:28`):

```lua
BuyGuildCharter(GuildRegistrarFrameEditBox:GetText());
```

**Arguments**

- **guildName**: `string` - Name of the guild you wish to purchase a guild charter for.

**Details**

There are two preconditions to using BuyGuildCharter:
# Must be talking to a *Guild Master* NPC.
# Must be on the *Purchase a Guild Charter* screen.

## BuyMerchantItem

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

__NOTOC__
Buys an item from a merchant.

```lua
BuyMerchantItem(index[, quantity])
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/MerchantFrame.lua:648`):

```lua
BuyMerchantItem(button:GetID(), split);
```

**Arguments**

- **index**: `number` - The index of the item in the merchant's inventory
- **quantity**: `number?` - Quantity to buy.

**Details**

If the item is sold in stacks, the quantity specifies how many stacks will be bought.

As of 4.1, the quantity argument behavior is different:
- If you do not specify quantity and the item is sold in stacks it will buy a stack.
- If you specify quantity it will buy the specified amount, sold in stacks or not.

The only limitation is the maximum stack allowed to buy from the merchant at one time, you can check this with the GetMerchantItemMaxStack function.

## BuyStableSlot

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Buys the next stable slot if the stable window is open and you can afford it.

```lua
BuyStableSlot()
```

Blizzard UI call (Era, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:2542`):

```lua
BuyStableSlot();
```

**Patch changes**

Patch 4.0.1: Removed.

## BuyTrainerService

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Buys a trainer service (e.g. class skills and profession recipes).

```lua
BuyTrainerService(index)
```

Blizzard UI call (Forever, `Blizzard_TrainerUI/Mainline/Blizzard_TrainerUI.lua:32`):

```lua
BuyTrainerService(ClassTrainer_GetSkillIndexForDisplayIndex(ClassTrainerFrame.selectedService));
```

**Arguments**

- **index**: `number` - The index of the service to train.

**Returns**

nil

