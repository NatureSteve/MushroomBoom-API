# Widget API (frames, textures, font strings, animations...)

Methods per widget type, from Ketho's dumps of each client. Methods are inherited: a `Button` also has every `Frame`, `Region`, `ScriptRegion`, `Object` and `FrameScriptObject` method.
Where Blizzard documents a method (the `FrameAPI*`/`SimpleFrameAPI` exports), the signature is linked.

| Widget type | Inherits | Forever | Retail | Era | TBC | MoP | Methods |
|---|---|---|---|---|---|---|---|
| [Alpha](Alpha.md) | Animation | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| [Animation](Animation.md) | Object, ScriptObject | ✓ | ✓ | ✓ | ✓ | ✓ | 32 |
| [AnimationGroup](AnimationGroup.md) | Object, ScriptObject | ✓ | ✓ | ✓ | ✓ | ✓ | 24 |
| [ArchaeologyDigSiteFrame](ArchaeologyDigSiteFrame.md) | Blob | ✓ | ✓ | · | · | ✓ | 0 |
| [Blob](Blob.md) | Frame | ✓ | ✓ | · | · | ✓ | 14 |
| [Browser](Browser.md) | Frame | ✓ | ✓ | ✓ | ✓ | ✓ | 12 |
| [Button](Button.md) | Frame | ✓ | ✓ | ✓ | ✓ | ✓ | 42 |
| [CheckButton](CheckButton.md) | Button | ✓ | ✓ | ✓ | ✓ | ✓ | 6 |
| [Checkout](Checkout.md) | Frame | ✓ | ✓ | ✓ | ✓ | ✓ | 8 |
| [CinematicModel](CinematicModel.md) | PlayerModel | ✓ | ✓ | ✓ | ✓ | ✓ | 15 |
| [ColorSelect](ColorSelect.md) | Frame | ✓ | ✓ | ✓ | ✓ | ✓ | 19 |
| [ControlPoint](ControlPoint.md) | Object | ✓ | ✓ | ✓ | ✓ | ✓ | 5 |
| [Cooldown](Cooldown.md) | Frame | ✓ | ✓ | ✓ | ✓ | ✓ | 46 |
| [DressUpModel](DressUpModel.md) | PlayerModel | ✓ | ✓ | ✓ | ✓ | ✓ | 22 |
| [EditBox](EditBox.md) | Frame, FontInstance | ✓ | ✓ | ✓ | ✓ | ✓ | 61 |
| [FlipBook](FlipBook.md) | Animation | ✓ | ✓ | ✓ | ✓ | ✓ | 10 |
| [FogOfWarFrame](FogOfWarFrame.md) | Frame | ✓ | ✓ | ✓ | ✓ | ✓ | 12 |
| [Font](Font.md) | FrameScriptObject, FontInstance | ✓ | ✓ | ✓ | ✓ | ✓ | 6 |
| [FontInstance](FontInstance.md) |  | ✓ | ✓ | ✓ | ✓ | ✓ | 18 |
| [FontString](FontString.md) | Region, FontInstance | ✓ | ✓ | ✓ | ✓ | ✓ | 37 |
| [Frame](Frame.md) | ScriptRegion | ✓ | ✓ | ✓ | ✓ | ✓ | 110 |
| [FrameScriptObject](FrameScriptObject.md) |  | ✓ | ✓ | ✓ | ✓ | ✓ | 21 |
| [GameTooltip](GameTooltip.md) | Frame | ✓ | ✓ | ✓ | ✓ | ✓ | 107 |
| [Line](Line.md) | TextureBase | ✓ | ✓ | ✓ | ✓ | ✓ | 8 |
| [LineScale](LineScale.md) | Animation | ✓ | ✓ | ✓ | ✓ | ✓ | 8 |
| [LineTranslation](LineTranslation.md) | Animation | ✓ | ✓ | ✓ | ✓ | ✓ | 2 |
| [MaskTexture](MaskTexture.md) | TextureBase | ✓ | ✓ | ✓ | ✓ | ✓ | 0 |
| [MessageFrame](MessageFrame.md) | Frame, FontInstance | ✓ | ✓ | ✓ | ✓ | ✓ | 15 |
| [Minimap](Minimap.md) | Frame | ✓ | ✓ | ✓ | ✓ | ✓ | 37 |
| [Model](Model.md) | Frame | ✓ | ✓ | ✓ | ✓ | ✓ | 65 |
| [ModelScene](ModelScene.md) | Frame | ✓ | ✓ | ✓ | ✓ | ✓ | 47 |
| [ModelSceneActor](ModelSceneActor.md) | Object | ✓ | ✓ | ✓ | ✓ | ✓ | 81 |
| [MovieFrame](MovieFrame.md) | Frame | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| [Object](Object.md) | FrameScriptObject | ✓ | ✓ | ✓ | ✓ | ✓ | 6 |
| [OffScreenFrame](OffScreenFrame.md) | Frame | ✓ | ✓ | ✓ | ✓ | ✓ | 8 |
| [Path](Path.md) | Animation | ✓ | ✓ | ✓ | ✓ | ✓ | 5 |
| [PlayerModel](PlayerModel.md) | Model | ✓ | ✓ | ✓ | ✓ | ✓ | 24 |
| [QuestPOIFrame](QuestPOIFrame.md) | Blob | ✓ | ✓ | · | · | ✓ | 3 |
| [RadialProgress](RadialProgress.md) | Animation | ✓ | ✓ | · | · | · | 4 |
| [Region](Region.md) | Region | ✓ | ✓ | ✓ | ✓ | ✓ | 7 |
| [Rotation](Rotation.md) | Animation | ✓ | ✓ | ✓ | ✓ | ✓ | 6 |
| [Scale](Scale.md) | Animation | ✓ | ✓ | ✓ | ✓ | ✓ | 8 |
| [ScenarioPOIFrame](ScenarioPOIFrame.md) | Blob | ✓ | ✓ | · | · | ✓ | 2 |
| [ScriptObject](ScriptObject.md) |  | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| [ScriptRegion](ScriptRegion.md) | Object, ScriptObject | ✓ | ✓ | ✓ | ✓ | ✓ | 78 |
| [ScrollFrame](ScrollFrame.md) | Frame | ✓ | ✓ | ✓ | ✓ | ✓ | 9 |
| [SimpleHTML](SimpleHTML.md) | Frame, FontInstance | ✓ | ✓ | ✓ | ✓ | ✓ | 5 |
| [Slider](Slider.md) | Frame | ✓ | ✓ | ✓ | ✓ | ✓ | 19 |
| [StatusBar](StatusBar.md) | Frame | ✓ | ✓ | ✓ | ✓ | ✓ | 28 |
| [TabardModel](TabardModel.md) | PlayerModel | ✓ | ✓ | ✓ | ✓ | ✓ | 15 |
| [Texture](Texture.md) | TextureBase | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| [TextureBase](TextureBase.md) | Region | ✓ | ✓ | ✓ | ✓ | ✓ | 50 |
| [TextureCoordTranslation](TextureCoordTranslation.md) | Animation | ✓ | ✓ | ✓ | ✓ | ✓ | 2 |
| [Translation](Translation.md) | Animation | ✓ | ✓ | ✓ | ✓ | ✓ | 2 |
| [UnitPositionFrame](UnitPositionFrame.md) | Frame | ✓ | ✓ | ✓ | ✓ | ✓ | 12 |
| [VectorGraphics](VectorGraphics.md) | Region | ✓ | ✓ | · | · | · | 4 |
| [VertexColor](VertexColor.md) | Animation | ✓ | ✓ | ✓ | ✓ | ✓ | 4 |
| [WorldFrame](WorldFrame.md) | Frame | · | · | · | ✓ | · | 0 |
