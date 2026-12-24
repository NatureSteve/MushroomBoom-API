# Events: V

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `VARIABLES_LOADED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_System](../api/C_System.md#variables_loaded) |
| `VEHICLE_ANGLE_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ | shouldShow: number? | [C_Vehicle](../api/C_Vehicle.md#vehicle_angle_show) |
| `VEHICLE_ANGLE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | normalizedPitch: number, radians: number | [Unit](../api/Unit.md#vehicle_angle_update) |
| `VEHICLE_PASSENGERS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Vehicle](../api/C_Vehicle.md#vehicle_passengers_changed) |
| `VEHICLE_POWER_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ | shouldShow: number? | [C_Vehicle](../api/C_Vehicle.md#vehicle_power_show) |
| `VEHICLE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Vehicle](../api/C_Vehicle.md#vehicle_update) |
| `VIEWED_TRANSMOG_OUTFIT_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TransmogOutfitInfo](../api/C_TransmogOutfitInfo.md#viewed_transmog_outfit_changed) |
| `VIEWED_TRANSMOG_OUTFIT_SECONDARY_SLOTS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TransmogOutfitInfo](../api/C_TransmogOutfitInfo.md#viewed_transmog_outfit_secondary_slots_changed) |
| `VIEWED_TRANSMOG_OUTFIT_SITUATIONS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TransmogOutfitInfo](../api/C_TransmogOutfitInfo.md#viewed_transmog_outfit_situations_changed) |
| `VIEWED_TRANSMOG_OUTFIT_SLOT_OPTION_CHANGED` | ✓ | ✓ | · | · | · | slot: TransmogOutfitSlot, option: TransmogOutfitSlotOption | [C_TransmogOutfitInfo](../api/C_TransmogOutfitInfo.md#viewed_transmog_outfit_slot_option_changed) |
| `VIEWED_TRANSMOG_OUTFIT_SLOT_REFRESH` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TransmogOutfitInfo](../api/C_TransmogOutfitInfo.md#viewed_transmog_outfit_slot_refresh) |
| `VIEWED_TRANSMOG_OUTFIT_SLOT_SAVE_SUCCESS` | ✓ | ✓ | ✓ | ✓ | ✓ | slot: TransmogOutfitSlot, type: TransmogType, option: TransmogOutfitSlotOption | [C_TransmogOutfitInfo](../api/C_TransmogOutfitInfo.md#viewed_transmog_outfit_slot_save_success) |
| `VIEWED_TRANSMOG_OUTFIT_SLOT_WEAPON_OPTION_CHANGED` | · | · | ✓ | ✓ | ✓ | slot: TransmogOutfitSlot, weaponOption: TransmogOutfitSlotOption | [C_TransmogOutfitInfo](../api/C_TransmogOutfitInfo.md#viewed_transmog_outfit_slot_weapon_option_changed) |
| `VIEW_HOUSES_LIST_RECIEVED` | ✓ | ✓ | ✓ | ✓ | ✓ | houseInfos: HouseInfo[] | [C_Housing](../api/C_Housing.md#view_houses_list_recieved) |
| `VIGNETTES_UPDATED` | ✓ | ✓ | · | · | · |  | [C_VignetteInfo](../api/C_VignetteInfo.md#vignettes_updated) |
| `VIGNETTE_MINIMAP_UPDATED` | ✓ | ✓ | · | · | · | vignetteGUID: WOWGUID, onMinimap: bool | [C_VignetteInfo](../api/C_VignetteInfo.md#vignette_minimap_updated) |
| `VOICE_CHAT_ACTIVE_INPUT_DEVICE_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_active_input_device_updated) |
| `VOICE_CHAT_ACTIVE_OUTPUT_DEVICE_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_active_output_device_updated) |
| `VOICE_CHAT_ACTIVE_VOICE_PROVIDER_CHANGED` | ✓ | ✓ | · | · | · | voiceProviderID: VoiceProviderID | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_active_voice_provider_changed) |
| `VOICE_CHAT_AUDIO_CAPTURE_ENERGY` | ✓ | ✓ | ✓ | ✓ | ✓ | isSpeaking: bool, energy: number | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_audio_capture_energy) |
| `VOICE_CHAT_AUDIO_CAPTURE_STARTED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_audio_capture_started) |
| `VOICE_CHAT_AUDIO_CAPTURE_STOPPED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_audio_capture_stopped) |
| `VOICE_CHAT_CHANNEL_ACTIVATED` | ✓ | ✓ | ✓ | ✓ | ✓ | channelID: VoiceChatID | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_activated) |
| `VOICE_CHAT_CHANNEL_DEACTIVATED` | ✓ | ✓ | ✓ | ✓ | ✓ | channelID: VoiceChatID | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_deactivated) |
| `VOICE_CHAT_CHANNEL_DISPLAY_NAME_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | channelID: VoiceChatID, channelDisplayName: cstring | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_display_name_changed) |
| `VOICE_CHAT_CHANNEL_JOINED` | ✓ | ✓ | ✓ | ✓ | ✓ | status: VoiceChatStatusCode, channelID: VoiceChatID, channelType: ChatChannelType, clubId: ClubId?, streamId: ClubStreamId? | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_joined) |
| `VOICE_CHAT_CHANNEL_MEMBER_ACTIVE_STATE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | memberID: VoiceChatID, channelID: VoiceChatID, isActive: bool | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_member_active_state_changed) |
| `VOICE_CHAT_CHANNEL_MEMBER_ADDED` | ✓ | ✓ | ✓ | ✓ | ✓ | memberID: VoiceChatID, channelID: VoiceChatID | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_member_added) |
| `VOICE_CHAT_CHANNEL_MEMBER_ENERGY_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | memberID: VoiceChatID, channelID: VoiceChatID, speakingEnergy: number | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_member_energy_changed) |
| `VOICE_CHAT_CHANNEL_MEMBER_GUID_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | memberID: VoiceChatID, channelID: VoiceChatID | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_member_guid_updated) |
| `VOICE_CHAT_CHANNEL_MEMBER_MUTE_FOR_ALL_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | memberID: VoiceChatID, channelID: VoiceChatID, isMutedForAll: bool | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_member_mute_for_all_changed) |
| `VOICE_CHAT_CHANNEL_MEMBER_MUTE_FOR_ME_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | memberID: VoiceChatID, channelID: VoiceChatID, isMutedForMe: bool | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_member_mute_for_me_changed) |
| `VOICE_CHAT_CHANNEL_MEMBER_REMOVED` | ✓ | ✓ | ✓ | ✓ | ✓ | memberID: VoiceChatID, channelID: VoiceChatID | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_member_removed) |
| `VOICE_CHAT_CHANNEL_MEMBER_SILENCED_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | memberID: VoiceChatID, channelID: VoiceChatID, isSilenced: bool | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_member_silenced_changed) |
| `VOICE_CHAT_CHANNEL_MEMBER_SPEAKING_STATE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | memberID: VoiceChatID, channelID: VoiceChatID, isSpeaking: bool | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_member_speaking_state_changed) |
| `VOICE_CHAT_CHANNEL_MEMBER_STT_MESSAGE` | ✓ | ✓ | ✓ | ✓ | ✓ | memberID: VoiceChatID, channelID: VoiceChatID, message: string, language: string | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_member_stt_message) |
| `VOICE_CHAT_CHANNEL_MEMBER_VOLUME_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | memberID: VoiceChatID, channelID: VoiceChatID, volume: number | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_member_volume_changed) |
| `VOICE_CHAT_CHANNEL_MUTE_STATE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | channelID: VoiceChatID, isMuted: bool | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_mute_state_changed) |
| `VOICE_CHAT_CHANNEL_PTT_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | channelID: VoiceChatID, pushToTalkSetting: cstring | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_ptt_changed) |
| `VOICE_CHAT_CHANNEL_REMOVED` | ✓ | ✓ | ✓ | ✓ | ✓ | channelID: VoiceChatID | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_removed) |
| `VOICE_CHAT_CHANNEL_TRANSCRIBING_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | channelID: VoiceChatID, isTranscribing: bool | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_transcribing_changed) |
| `VOICE_CHAT_CHANNEL_TRANSMIT_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | channelID: VoiceChatID, isTransmitting: bool | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_transmit_changed) |
| `VOICE_CHAT_CHANNEL_VOLUME_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | channelID: VoiceChatID, volume: number | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_channel_volume_changed) |
| `VOICE_CHAT_COMMUNICATION_MODE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | communicationMode: CommunicationMode | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_communication_mode_changed) |
| `VOICE_CHAT_CONNECTION_SUCCESS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_connection_success) |
| `VOICE_CHAT_DEAFENED_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isDeafened: bool | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_deafened_changed) |
| `VOICE_CHAT_DISCORD_SETTINGS_UPDATED` | ✓ | ✓ | · | · | · |  | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_discord_settings_updated) |
| `VOICE_CHAT_ERROR` | ✓ | ✓ | ✓ | ✓ | ✓ | platformCode: number, statusCode: VoiceChatStatusCode | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_error) |
| `VOICE_CHAT_INPUT_DEVICES_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_input_devices_updated) |
| `VOICE_CHAT_LOGIN` | ✓ | ✓ | ✓ | ✓ | ✓ | status: VoiceChatStatusCode | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_login) |
| `VOICE_CHAT_LOGOUT` | ✓ | ✓ | ✓ | ✓ | ✓ | status: VoiceChatStatusCode | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_logout) |
| `VOICE_CHAT_MUTED_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isMuted: bool | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_muted_changed) |
| `VOICE_CHAT_OUTPUT_DEVICES_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_output_devices_updated) |
| `VOICE_CHAT_PENDING_CHANNEL_JOIN_STATE` | ✓ | ✓ | ✓ | ✓ | ✓ | channelType: ChatChannelType, clubId: ClubId?, streamId: ClubStreamId?, pendingJoin: bool | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_pending_channel_join_state) |
| `VOICE_CHAT_PTT_BUTTON_PRESSED_STATE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isPressed: bool | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_ptt_button_pressed_state_changed) |
| `VOICE_CHAT_SILENCED_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isSilenced: bool | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_silenced_changed) |
| `VOICE_CHAT_SPEAK_FOR_ME_ACTIVE_STATUS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_speak_for_me_active_status_updated) |
| `VOICE_CHAT_SPEAK_FOR_ME_FEATURE_STATUS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_speak_for_me_feature_status_updated) |
| `VOICE_CHAT_TTS_PLAYBACK_BOOKMARK` | ✓ | ✓ | ✓ | ✓ | ✓ | utteranceID: number, bookmarkName: cstring | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_tts_playback_bookmark) |
| `VOICE_CHAT_TTS_PLAYBACK_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ | utteranceID: number, status: VoiceTtsStatusCode | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_tts_playback_failed) |
| `VOICE_CHAT_TTS_PLAYBACK_FINISHED` | ✓ | ✓ | ✓ | ✓ | ✓ | utteranceID: number | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_tts_playback_finished) |
| `VOICE_CHAT_TTS_PLAYBACK_STARTED` | ✓ | ✓ | ✓ | ✓ | ✓ | utteranceID: number | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_tts_playback_started) |
| `VOICE_CHAT_TTS_SPEAK_TEXT_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | status: VoiceTtsStatusCode, utteranceID: number | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_tts_speak_text_update) |
| `VOICE_CHAT_TTS_VOICES_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_tts_voices_update) |
| `VOICE_CHAT_VAD_SETTINGS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_vad_settings_updated) |
| `VOICE_CHAT_VOICE_PROVIDERS_AVAILABLE_CHANGED` | ✓ | ✓ | · | · | · |  | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_voice_providers_available_changed) |
| `VOICE_CHAT_VOICE_PROVIDER_CHANGED` | ✓ | ✓ | · | · | · | voiceProviderID: VoiceProviderID | [C_VoiceChat](../api/C_VoiceChat.md#voice_chat_voice_provider_changed) |
| `VOTE_KICK_REASON_NEEDED` | ✓ | ✓ | ✓ | ✓ | ✓ | name: cstring, resultGUID: WOWGUID | [C_PartyInfo](../api/C_PartyInfo.md#vote_kick_reason_needed) |
