# D01　地形・地表・植生・歩行の全景再設計

尾根から川岸までの可視地形、幹と主枝から組み直した植生、地表への配置、歩行支持との接触を一組の設計候補として保存した。全景比較は47頁。採用済みの道筋・支持原本、草花C、根元J、旧37頁の若マツの比較基準を引き継ぐ。

[比較PDF](../../d01-landscape.pdf) ／ [判定票](../../d01.md) ／ [詳細設計](../../../phase-01.md) ／ [横移動映像](render/landscape-lateral.mp4) ／ [他担当への差替え](handoff.md)

## 見る順序

| 頁 | 内容 | 編集原本 |
|---|---|---|
| 3〜6、11〜14 | 無地の全景と土地別の旧新 | [地形4立地](terrain/README.md) |
| 7〜10 | 木と低木の幹・主枝・葉群 | [植生9原本](flora/README.md) |
| 15〜24 | 材を付けた同じ形と全景 | [撮影と旧原本の登録](render/README.md) |
| 25〜28 | 樹種、若マツ基準、葉の透過輪郭 | [植生の図版台帳](flora/media-manifest.json) |
| 29〜36 | 引き・足元・川岸、草花Cと根元Jの接地 | [全景の配置原本](render/scene-manifest.json) |
| 37〜43 | 道、根元、岸、火山の断面と支持別案 | [断面検算](terrain/section-check.json) |
| 44〜47 | 横移動、判定、他担当への図版差替え | [毎コマのカメラ](render/motion-cameras.json)、[差替え台帳](handoff.md) |

## 編集できる原本

| 対象 | ファイル | 編集と再生成の関係 |
|---|---|---|
| 地形 | `terrain/*-new.bbmodel`、同名NPZ | 四立地の可視面をBlockbenchの共有頂点の面として保存。NPZは撮影用の三角形・材・角点高の同じ形。 |
| 地形の入力 | `terrain/landform-inputs.json`、`landforms.py` | 尾根、露頭、くぼみ、侵食端、堆積棚、海岸、火山の制御値を編集してNPZを再生成。 |
| 樹木・低木 | `flora/*.bbmodel` | 根・幹・主枝・葉を要素別に編集。テクスチャを埋込み、原寸と葉のUV窓を保存。 |
| 植生の入力 | `flora/architecture.json`、`build_flora.py` | 各種の幹径、分岐高、枝角度、葉群を編集してBBMODELを再生成。 |
| 配置 | `render/communities.json`、`plant-placement-*.json` | 群落核・密度・土地への適性を入力。Cの元ID・元位置・候補位置・非表示理由を追跡。 |
| 視点と光 | `render/cameras.json`、`motion-cameras.json`、`flora/plate-cameras.json` | 旧新の同じ視点、光、画角、縮尺を保存。横移動は毎コマの3Dカメラを保持。 |
| 比較冊子 | `book.json`、`book.py` | 頁の順序・題・説明・図版参照・下書き表示を編集し、PDFを再生成。 |
| 支持別案 | `terrain/section-*.csv`、`volcano-retreat.csv` | 元支持面と新可視面の高さを同じ位置で比較。採否は判定票へ記入。 |

世界座標はX東・Y上・Z南、距離はm。1ブロック＝1 m、Blockbenchの16単位＝1 m、材の基準は16画素/m。BBMODELで直接編集した形は、そのファイルを次版の造形原本として登録し、撮影入力の参照と検算を更新する。パラメータからの再生成は、その入力値に基づくモデルを出力する。

## 原本の継承と今回の判断

- 元の地形・支持原本は `docs/progress/09.1-01/futaiwa/terrain/basin.npz` と `route.csv`。採用道305地点の0.6 m角足元を新旧の描画三角形上で照合した。
- Jの下部466面と頂点・UV・原位置を保持し、新幹の4頂点を上端へ接続した。Cの原株5737草・519花の全IDと元配置を保存した。新配置は候補表で追跡する。
- 新しい木・低木9原本、開けた林相、Cの移動・非表示、J以外の根の地表追従、共通設計窓外の48 mの隣地は今回の設計判断。採用待ちとして判定票へ残す。
- 水面との交線を保ちながら、陸側の岸形を再構成した。露頭の割れ付近の1 mセル由来の刻み、海岸木の樹冠反復、地表の材境と群落密度を全景の判定項目へ残す。
- 河口・砂浜・岩礁・火山は保存済みの旧生成域を倍率1で登録した。旧材と背景の登録が揃わない23〜24頁は下書き。41頁の堆積棚は新岸の水接触登録待ちの下書き。

## 再生成

リポジトリのルートを作業場所にする。Python、NumPy、SciPy、Matplotlib、Pillow、PyMuPDF、fontTools、C++17、FFmpeg、Noto Sans CJK JPを使用する。字体のファイル参照は `book.py` と各描画コードに記載している。

```bash
python docs/experience-design/owner-reviews/supplement/d01-landscape/terrain/landforms.py
python docs/experience-design/owner-reviews/supplement/d01-landscape/terrain/export_blockbench.py
python docs/experience-design/owner-reviews/supplement/d01-landscape/terrain/sections.py
python docs/experience-design/owner-reviews/supplement/d01-landscape/flora/build_flora.py
python docs/experience-design/owner-reviews/supplement/d01-landscape/render/restore_inputs.py build/d01-review
python docs/experience-design/owner-reviews/supplement/d01-landscape/flora/plates.py
python docs/experience-design/owner-reviews/supplement/d01-landscape/flora/contact_plate.py
python docs/experience-design/owner-reviews/supplement/d01-landscape/flora/plant_contact.py
python docs/experience-design/owner-reviews/supplement/d01-landscape/flora/verify_flora.py
python docs/experience-design/owner-reviews/supplement/d01-landscape/flora/register_media.py
python docs/experience-design/owner-reviews/supplement/d01-landscape/render/extract_old_sites.py
python docs/experience-design/owner-reviews/supplement/d01-landscape/render/render.py --inputs build/d01-review --mode all
python docs/experience-design/owner-reviews/supplement/d01-landscape/render/compare_sites.py --inputs build/d01-review
python docs/experience-design/owner-reviews/supplement/d01-landscape/render/compare_sites.py --inputs build/d01-review --volcano
python docs/experience-design/owner-reviews/supplement/d01-landscape/render/verify_render.py
python docs/experience-design/owner-reviews/supplement/d01-landscape/book.py
python docs/experience-design/owner-reviews/supplement/d01-landscape/audit.py
```

生成と検算の詳しい引数は各担当のREADMEとコードへ記録した。入力を編集した版では `render/final-input-snapshot.json` を撮影前に更新し、その版で全画像と動画を撮り直す。図版の出典・カメラ・新側に使うモデルを照合し、揃わない図は下書きへ戻す。

## 照合記録

| 記録 | 対象 |
|---|---|
| [基点](baseline.json) | 固定版と採用済み原本のハッシュ |
| [頁別照合](page-audit.json) | 全頁の画像、旧比較の役割、新原本、下書きの区別 |
| [冊子検版](pdf-verification.json) | 頁数、文字、画像、リンク、全頁の目視確認 |
| [地形](terrain/terrain-check.json) | 原支持の保存、地域別形状、可視面の差 |
| [断面](terrain/section-check.json) | 道の305標本、水面交線、断面と元火山退路 |
| [植生](flora/verification.json) | 葉UV、枝側基部、保存J、原本別の形状 |
| [描画](render/render-verification.json) | 撮影入力、全静止画、動画240コマの復号 |

実機の歩行・接地・風・LOD・透過ちらつき・描画負荷、Blockbench操作画面での読込は未検証。新しい支持候補と全景の採否は判定票に保留欄を残した。

## 保存履歴

基点は `a3666fbce4d9f1d0612d43ef12b9989d7c8271ca`。旧49頁版を不採用の比較履歴として保存し、原本と作業記録から小さいコミットで更新した。今回のPDFの名前は `d01-landscape.pdf`。既存の `d01.pdf` は他担当の固定頁参照にも使われる49頁履歴で、同一バイト列を保っている。[作業記録](work-log.md) ／ [旧49頁版](../../history/d01-a3666fb.pdf)
