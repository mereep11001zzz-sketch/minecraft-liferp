# D01の植生原本と比較図

海岸木127、尾根のマツ、水辺のハンノキは、幹径、主枝の分かれる高さ、枝の方向、樹冠の輪郭から再設計した候補。低木は林縁の広がりを確かめる代表形状。採用の判断はD01全景の比較と合わせて行う。

## 読む順番

|順|見る図|判定対象|
|---|---|---|
|1|[海岸木の骨格と無地](coast-form.jpg)、[尾根のマツ](pine-form.jpg)、[水辺のハンノキ](alder-form.jpg)|同じ視点・照明・縮尺で旧と新を比較。主枝の高さと角度、枝間の空き、樹冠が広がる方向を指す。|
|2|[海岸木の材](coast-material.jpg)、[マツの材](ridge-pine-material.jpg)、[ハンノキの材](alder-material.jpg)|正面・横90°・下から60°。各段の左右で同じカメラ。枝から葉への連続と前後の厚みを指す。|
|3|[海岸木の透過](coast127-alpha.jpg)、[マツの透過](ridge-pine-alpha.jpg)、[ハンノキの透過](alder-alpha.jpg)|木部を外した葉の輪郭。各方向で樹冠内部の空きと周縁の厚みを記録する。|
|4|[同縮尺の樹形](species.jpg)、[低木の骨格と材](shrub-structure.jpg)、[根元Jの接続](J-root-contact.jpg)|若マツ37頁の基準、樹種・立地の差、接地、J下部と新幹のつながりを確認する。|
|5|[草花Cの原寸比](C-registered.jpg)、[草花Cの株元](C-contact.jpg)|草949・4249、輪花367を元の株座標で旧・新地表へ置き、形と地面への入りを確認する。|

## 原本

BlockbenchのFree Model形式。1 mは16エディタ単位。幹元をローカル原点とし、Yが上、XとZが水平。葉面のUVは実寸16画素/m。木部と葉の画素は各比較元のPNGをそのままモデルへ内蔵した。

|原本|新しく決めた形|引き継いだ部位|
|---|---|---|
|[coast127.bbmodel](coast127.bbmodel)|低い初枝、陸側-Xへ伸びる幹と枝、前後に分かれる新梢、上下に厚みのある葉群|保存版127の樹皮と葉の画素。海側を+Xと置く方向はD01の設計上の仮定。|
|[ridge-pine.bbmodel](ridge-pine.bbmodel)|高い初枝、不揃いな主枝間隔、側方へ伸びる枝と頂部の芯|T076-121の根元J下部466面の頂点・面・UV。元の世界位置はX76.50、Y77.9375、Z121.50 m。|
|[forest-pine.bbmodel](forest-pine.bbmodel)|同じ尾根マツの上部に、地表へ置く標準根を組み合わせる|保存済みのマツの画素。全景の他個体に使う。|
|[alder.bbmodel](alder.bbmodel)|低い二又、上向きの幹、枝端から横と前後へ張り出す広葉冠|T061-094の樹皮と葉の画素。|
|[shrub.bbmodel](shrub.bbmodel)|根際から分かれる3方向の枝と林縁の不揃いな輪郭|保存済み広葉樹の画素。種と成長状態の管理はD03既存仕様を参照する。|
|[forest-pine-a.bbmodel](forest-pine-a.bbmodel)、[forest-pine-b.bbmodel](forest-pine-b.bbmodel)|7主枝の低い初枝と片側冠、5主枝の高い初枝と小ぶりな冠|各原本は主枝の座標と本数から違いを作り、葉の原寸・UVを引き継ぐ。|
|[alder-bank.bbmodel](alder-bank.bbmodel)、[shrub-edge.bbmodel](shrub-edge.bbmodel)|低い二又から岸へ張る冠、高さの異なる枝軸を持つ低木|既存の広葉材。林縁の背景へ原寸で配置する変種。|

[architecture.json](architecture.json)に幹の中心座標・直径、主枝の始点高さ・中継点・端点、根の端点をm単位で収録。各葉群の位置と方向は固定seedで再生成できる。主枝の本数を増やす量産操作より先に、この座標で樹形を調整する。太枝は連続する立体面、葉先は透過面。新梢は最小径0.0625 mを使う。

若マツは保存済み[37頁の比較原本](../../d01/T043-010-crown.bbmodel)を独立した基準として表示した。草花Cの形と株、根元Jの原本は元ファイルから参照する。新たな林床配置は各場面の全景原本の担当範囲で記録する。

## 群落と裸地

|土地|D01の配置意図|全景で確かめる場所|
|---|---|---|
|双岩沢|尾根のマツ、湿った岸のハンノキ、林縁の低木、林床Cの大小のまとまりを地形の高低に合わせる|採用道の支持面、Jの根際、土のたまるくぼみ、岩と草の境。Cの採用代表株は元位置を照合する。|
|下流・河口|水路際の裸地と、少し高い土の植生域を分けて配置|中州の先端、岸の崩れ、植生のまとまりの内外で低木の密度が変わる位置。|
|砂浜・岩礁|裸砂と岩の外形を読み取れる空き、陸側の低木と風衝木を別々の広がりにする|海側の低い枝、根の土への入り、裸地を横切る視線、岩の割れ目のまばらな植生。|
|火山の固定地形|古い棚の土のたまりに少量の植生、露岩のまとまりと裸地を大きく読む|溝と古い棚のつながり、既存の退路、植生のあるくぼみ。|

この表はD01の静止形態と配置意図を扱う。D03の成長時間やD02の着雪・風・水位の時間変化は各正本から引き継ぐ。

## 接続と検算

[verification.json](verification.json)は保存後のbbmodelを再読込した結果。全葉面の基部に不透明テクセルがあり、平面性と16画素/mを確認した。海岸木、ハンノキ、通常根のマツ、低木の新しい木部は旧原本との完全一致三角形が0。尾根のT076-121はJの466面が一致する。

Jの下部は旧root-trunk要素のY16未満に収まる面を頂点・UVごと引き継ぎ、新幹の第1リングを旧上端4頂点へ接続した。リングは幹元原点から約0.62～0.66 m。根元接続図は旧・新地形NPZから同じ範囲を切り出しており、斜め2方向と地表を外した状態を記録した。この2方向では新しい空隙は見えていない。保存された根の側面の張り出しは図中に残る。全周と実機の接地は未検証。

同じモデルは設計用レンダラーで読込済み。Blockbench UIでの操作、Minecraft内の見え方、透過のちらつき、風、LOD切替、靴底、木部衝突、描画負荷は実機検証へ残る。面数は検証入力として記録し、実機の性能上限は実測後に判定する。

[C-samples.npz](C-samples.npz)は採用Cの3株だけを元の三角形・材・UVのまま抜き出した再撮影入力。[由来記録](C-source-registration.json)に元配列・所有株ID・抜出し三角形のSHA256を残す。[株元の検算](C-contact-verification.json)は、新旧の実際の描画三角形をX/Z座標で交差させて地表高を求めた。3株とも一致する。保存済みの全C原本は既存のprogress以下にある。

図を作った時のモデル・地形と画像のSHA256を[モデル図の由来](plate-provenance.json)、[J接続図の由来](J-contact-provenance.json)、[C図の検算](C-contact-verification.json)へ記録し、[図版台帳](media-manifest.json)で現在の実ファイルと一致することを検査する。

## 再生成

Python 3、NumPy、Pillow、C++17、Noto Sans CJK JPを使用する。比較図は保存済みfigure-source.zip内のraster.cppを1件だけ読み出し、一時ディレクトリでコンパイルする。

```sh
python build_flora.py
python verify_flora.py
python plates.py
python contact_plate.py
python plant_contact.py
python register_media.py
```

[model-checks.json](model-checks.json)が原本由来・部品数・寸法、[plate-cameras.json](plate-cameras.json)が各図のカメラ、[J-contact-cameras.json](J-contact-cameras.json)がJ接続図の撮影条件。地形NPZが更新された際は接続図も同じ正本から再出力する。
