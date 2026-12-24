# Events

Every event each client can fire (Ketho's dumps plus Blizzard's docs). Payloads come from Blizzard's docs where documented (linked), else from the wiki-derived annotations (Retail-centric, marked *wiki*).

Note: `COMBAT_LOG_EVENT_UNFILTERED` has no payload; call `CombatLogGetCurrentEventInfo()` in the handler. See [../guides/addon-cookbook.md](../guides/addon-cookbook.md).

**Callback event** marks events that Blizzard's export flags `CallbackEvent`. Blizzard's own UI listens to them with `RegisterEventCallback` rather than `RegisterEvent`; `C_EventUtils.IsCallbackEvent(name)` tells them apart in game.

| Letter | Count |
|---|---|
| [A](A.md) | 143 |
| [B](B.md) | 74 |
| [C](C.md) | 319 |
| [D](D.md) | 30 |
| [E](E.md) | 43 |
| [F](F.md) | 16 |
| [G](G.md) | 134 |
| [H](H.md) | 109 |
| [I](I.md) | 62 |
| [J](J.md) | 1 |
| [K](K.md) | 1 |
| [L](L.md) | 88 |
| [M](M.md) | 43 |
| [N](N.md) | 32 |
| [O](O.md) | 15 |
| [P](P.md) | 204 |
| [Q](Q.md) | 33 |
| [R](R.md) | 48 |
| [S](S.md) | 137 |
| [T](T.md) | 110 |
| [U](U.md) | 137 |
| [V](V.md) | 68 |
| [W](W.md) | 23 |
| [Z](Z.md) | 3 |
