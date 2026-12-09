# 全景の旧新撮影

撮影用ソフトウェアと固定カメラはこのフォルダで管理する。入力は親フォルダの地形とBlockbench植生原本、保存済み草花Cと根元J。

単位はm。X東、Y上、Z南。各旧新対はカメラ・照明・露出・画角を共有し、旧新両方で16画素/mの材を使用する。形の撮影ではRGBを無地に置き換え、葉のalphaだけを保持する。地表と草花の隠れ方を含めて深度バッファで描画する。

設計用の静的描画。ゲームエンジン内の歩行・衝突・接地・負荷の試験結果は判定票で扱う。

採用Cは検算済みの株を剛体インスタンス化して新地表へ配置する。原株の形状・材・内部接合・寸法を保持し、裸地と水域を植生配置から除く。Jは指定位置の原本を使う。配置と再撮影条件は scene-manifest.json と cameras.json に記録する。

## 比較条件と造形の検査

旧新両側へ同じ方向光、光量、カメラ、画角、頂点法線の補間規則を適用する。連続面は法線を共有し、隣接面の方向差が大きい折れ目で分離する。補間前の futaiwa-overview-flat.jpg と補間後の futaiwa-overview-clay.jpg は同一の三角形頂点座標を使う。shot-manifest.json に両方の座標SHA-256があり、verify_render.py で一致を検算する。地形形の判断には両図と担当の断面図を併用する。

背景木の原寸を保ち、forest-pine-a、forest-pine-b、alder-bank、shrub-edge の別骨格を立地に配置する。葉UVは原稿の窓を維持する。土のある群落核から周縁へ密度を下げ、根が占める地表の9点を照合する。新たな配置では道から木の幹元を2.5m、低木を3.2m以上離す。これらは見本の配置条件として記録する。海岸木は原本の海側方向を岸の法線へ合わせる。風下の葉の広がりが各個体で海側へ逆転しないようにする。

根元Jの原本と座標は厳密に保つ。背景用の根では根の下部を候補地表へ追従させ、接地変位と原本ハッシュを scene-manifest.json に残す。地表からの高さ変化、根の実体、木の大きさ、地表と株元の隠れ方を設計撮影で確認する。実機接地の結果は担当判定票の未検証欄へ残す。

## 他の土地の旧新対照

河口の保存原本は phase-02-nature-source.zip の natural-environment/nature.cpp、砂浜・岩礁は phase-02-wave-source.zip の source/terrain.hpp を使う。保存済みの生成関数を直接呼び、元の生成域を保って三角形を取り出す。取り出した地形へ剛体の平行移動と回転を適用する。倍率は1。

archived-site-provenance.json に元ZIP・明示抽出したメンバー・生成関数・領域・変換を記録する。地形単独の旧新比較は、旧新原本の両方が持つ共通の範囲へ両側を切り出す。旧砂浜の西端2mを比較範囲から外し、X−48〜62m、Z64〜93.5mを両側で共有する。材と背景の登録が揃わない比較には画像内へ下書き表示を置く。全景の候補は別の各 overview-textured.jpg で確認できる。

旧火山は terrain/landforms.py の native_volcano() が固定版ZIP原本から復元する原1/16m標高を全密度で使う。旧新どちらも面法線の同一条件で描く。溶岩の流動・固化・熱の状態はD05-Vへ引き継ぐ。

## 再生成

リポジトリのルートで実行する。Python、NumPy、SciPy、Pillow、C++17、FFmpegとNoto Sans CJK JPを使う。

    python docs/experience-design/owner-reviews/supplement/d01-landscape/render/restore_inputs.py build/d01-review
    python docs/experience-design/owner-reviews/supplement/d01-landscape/render/extract_old_sites.py
    python docs/experience-design/owner-reviews/supplement/d01-landscape/render/render.py --inputs build/d01-review --mode all
    python docs/experience-design/owner-reviews/supplement/d01-landscape/render/compare_sites.py --inputs build/d01-review
    python docs/experience-design/owner-reviews/supplement/d01-landscape/render/compare_sites.py --inputs build/d01-review --volcano
    python docs/experience-design/owner-reviews/supplement/d01-landscape/render/verify_render.py

final-input-snapshot.json は今回の確定原本のハッシュ。再編集後は撮影前に新しい入力版の一覧を作り、撮影後の原本と照合する。今回の検算は render-verification.json に保存する。

## 共通範囲の検算

compare_sites.py のSHA-256を各登録画像の comparison_registration と archived-site-provenance.json に保存する。verify_render.py は両台帳の一致と、切り出した旧新のX・Z端点が一致することを確認する。

| 土地 | 共通X範囲 m | 共通Z範囲 m |
|---|---|---|
| 下流・河口 | 28.9〜93.9 | 37.4〜109.4 |
| 砂浜 | −48〜62 | 64〜93.5 |
| 岩礁 | 15〜113 | 41〜78 |
| 火山固定地形 | 12〜99.9375 | 8〜95.9375 |

河口の表は単精度座標の端数を読みやすく丸めた値。実際の端点と許容誤差は登録JSONに記録する。今回の4比較の旧新端点差は0m。
