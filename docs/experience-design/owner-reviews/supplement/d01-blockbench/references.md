# D01 参考台帳｜作品を見る理由と、見ていない範囲

[地形・材の詳細台帳](references-terrain.md) ／ [植生・林床の詳細台帳](references-vegetation.md) ／ [既存原本の監査](baseline-audit.md)

## 今回の結論

参考作品の完成画は、形の役割を考える出発点にする。原本の内部、UV、接合、実寸を見ていない作品から、それらを確認済みとは結論しない。**外部作品の編集原本を取得・解析できた件数は0**。原本の公開表示と取得済みを区別する。D01の新原本は独自に作成し、元作品のモデル・テクスチャを転用しない。

公式ガイドは原文全文を確認した。大形と細部の役割、必要最小限の要素、意味のある回転、透過平面、画素尺度、反復検査を設計へ適用する。連続する小階段への置換も避ける。Blockbenchのギャラリー全体がMinecraftの作風の合格例という意味ではない。[原文](https://blockbench.net/wiki/guides/minecraft-style-guide/)

## 調査した参考の一覧

「制作根拠」は作者・公式の説明。「見る箇所」は実画面または明示した未確認対象。「詳細」は画像座標・時刻・採る／採らない点を持つ詳細台帳の番号。

| 作品／作者／URL | 制作根拠と閲覧状態 | D01で判断する箇所 | 詳細 |
|---|---|---|---|
| [Cozy Cabin／Shroomy・RedstoneMvv](https://blockbench.net/gallery/) | 公式掲載と作者帰属。完成画を視認。部位ごとの工程・原本は未確認 | 土と草の島状の移行、道端、幹の見える樹冠。右の滑らかな斜面は採らない | T-01／V01 |
| [Arctic explorer／Wacky](https://wackyblocks.artstation.com/projects/r9oyq2) | 作者がBlockbench造形・塗装、Blender照明・描画を明記。完成画視認 | 雪崖の大きな上面と側壁、岩棚の厚み。雪・照明演出はD01へ移さない | T-02 |
| [Rock Formation／voxelated](https://blockbenchworkshop.com/model/voxelated/rock-formation) | Generic bbmodel・3要素・64×64・CC BY表示。取得未了 | 少数の岩塊で輪郭を作る仮説。原本の3要素の接合・UVは未検証 | T-03 |
| [Fantasy／morange・PeacedoveWum](https://blockbench.net/gallery/) | 公式掲載、完成画視認。地形部位の工程は未確認 | 同方向の岩体と別方向の崩れた塊。尖塔の誇張は採らない | T-04 |
| [Overgrown Train Station／NeptuneCoffee・Dankbarkeit（現名depawo）](https://contests.blockbench.net/contests/14) | 公式帰属と完成画視認 | 隙間・縁・高さによる林床密度差。暗部から接合を推定しない | T-05／V03 |
| [Rock／voxelated](https://blockbenchworkshop.com/model/voxelated/rock) | 1要素・公開原本表示。取得未了 | 単岩と複数岩塊の役割差。地形全体への拡大コピーは採らない | T-06 |
| [How to make seamless textures／voxelated](https://blockbenchworkshop.com/tutorial/voxelated/how-to-make-seamless-textures) | 作者の制作手順本文を確認 | 反復面を隣に並べて境界を確認。模様の複製はしない | T-07 |
| [Floating island／Poteto](https://sketchfab.com/3d-models/floating-island-2f61868b62994f2fb2c06c2de5ffa697) | 作者のBlockbench造形・塗装説明と制作動画リンク。フレーム未視認 | 島の上面と断面。操作・時刻を確認済みにしない | T-08 |
| [Harvest／BonoGakure・GlenFebrian](https://contests.blockbench.net/contests/18) | 公式帰属、完成画視認 | 低い二又と枝ごとの葉塊。果樹園の配列は自然林に流用しない | V02 |
| [Fancy Foliage／Wacky](https://wackyblocks.artstation.com/projects/lR2V4a) | 作者ページと初期静止画。3Dビューアーはエラー、原本未確認 | 幹枝と葉群の関係を問う参考。裏面・接続を断定しない | V04 |
| [Foliage tutorial／Moira's Manor](https://www.youtube.com/watch?v=Qzhuudp9vEI) | 時間付き字幕を確認。映像フレームは表示されず | 13:11–13:38の透け穴、16:40／18:52の背景比較という説明。64pxの模倣は採らない | V05 |
| [Better Leaves／ArtsByKev](https://www.youtube.com/watch?v=a00Xv-cg-vU) | 作者の説明・リンク。映像フレーム未視認 | 葉の外周を検討する手がかり。確認済みの制作方法には数えない | V06 |
| [Christmas Tree／9greenworks](https://blockbenchworkshop.com/model/9greenworks/christmas-tree-season-2-contest) | 回転プレビューと原本表示。Downloadはアカウント作成画面へ遷移、取得なし | 葉群の厚みと下側。飾り・季節用途はD01へ転用しない | V07 |

## 同じ論点で違う作り方を比較する

| 論点 | 参考の対照 | D01独自見本 | 図で問うこと |
|---|---|---|---|
| 尾根・斜面・崖 | Cabinの連続斜面／ArcticとFantasyの厚い岩体 | 双岩沢A：主方向を持つ岩体。B：張り出す岩棚と土のポケット | 無地でも肩、割れ、棚の下面を指せるか。小石や色だけの差ではないか |
| 地表境界 | Cabinの土色の入り込み／Fantasyの硬い露岩端 | 硬い露岩縁、凹部の土、草の侵入、踏圧を別マスクと形で設計 | 全境界が同幅の縁取り・ぼかしにならないか |
| 幹・枝・葉 | Cabinの高い針葉樹／Harvestの低い分岐樹 | 同じ骨格の透過面中心Aと葉群＋外周面B | 葉なし、横、下側で枝から葉を追えるか。板／箱の印象が残るか |
| 林床 | Cabinの開けた地表／Trainsの隙間ごとの密度 | 草花C保持、低木、倒木、裸地の位置を同じ全景へ配置 | 全面散布に戻らず、通路と接地が読めるか |
| 材の尺度 | ガイド／voxelatedの反復検査 | 実バニラ材の3×3m壁と1／2／4mの境界片 | 粒、色、UV伸び、反復を同時に比較できるか |

## 見つからなかった項目を埋める方法

河口・砂浜／岩礁・火山・実寸の尾根全体には、今回の条件を満たす編集原本と、フレームまで確認できる制作動画が不足した。検索範囲・除外例は両詳細台帳へ記録した。NPS・NOAA・USGS等の地形資料から「母岩→割れ→崖裾の堆積」「低い泥砂地と高い乾地」「砂の堆積と岩礁の硬い縁」「古い岩棚と表層岩屑」を仮説として置き、独自原本の全景・断面で反証できるようにする。

追加した論点は、岩棚の裏、部品の接続端、土と岩の上下、地表のUV位相、葉の真横・裏側、倒木の支持、意図した露根と浮きの区別、遠景の反復、測域端、踏圧4状態、岸の再冠水、性能上限時の見分け。参考が不足した項目に無関係な作品を足して件数を揃えない。

## 除外した制作根拠

WackyのTiny Floating IslandはBlender造形・Blockbench塗装。公式ギャラリー3.8の背景木はBlender制作、3.2の砂利はBlender配置・描画。The RidgeはAI-used表示で手作業の制作工程が未確認。これらをBlockbenchで地形や木を造形した証拠に使わない。作者の権利表示・原本未取得は詳細台帳へ残す。

## Blockbenchでの独自原本確認

Web版5.2.4を起動したが、`Error creating WebGL context. Try to update your web browser.` が表示され、一度の再読込後も同じ状態だった。原本読込まで到達していない。以下の比較は保存したBBMODELの幾何・材を読み込むオフライン設計描画であり、Blockbench操作画面・Minecraft実機画面ではない。この条件は比較PDFと判定票の先頭にも置く。
