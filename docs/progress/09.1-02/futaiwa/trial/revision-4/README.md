# 双岩沢 09.1-02　22頁版の試遊候補

**R4.2の検証状況**　R4.1は尾根に入場した後、地表の初回描画で停止した。R4.2で仕上げの準備順を修正し、JARを照合済み。Linux実ゲームで初回描画、視点操作、歩行と保存・再入場を確認した。[実ゲーム映像とWindows入口](R4.2-handoff.md)。[R4.2のSHA・検証結果](R4.2.md) ／ [R4.1の診断フック検証](R4.1.md)

**旧R4の再開点**　正常な別PCで専用の一人用セーブ `Futaiwa-09102-R4` を開き、尾根の開始位置、通常歩行、途中で保存して再び入った位置を確認する。葉、幹の接続、幹径、地表3区間の採否を部位ごとに記録する。足元急落の再現と性能の合否は別欄。今回はこのPCでMinecraftを起動していない。

候補 `liferp-futaiwa-0.9.1-02-r4.jar` ｜ SHA-256 `47bbad9a7569e3c56b834f5a2c584505150b23e8ee6ef4912c31c742301f0a00` ｜ Minecraft Java 26.1.2・NeoForge 26.1.2.130・Temurin 25.0.5.1。作業ブランチ `codex/09-1-02-futaiwa`。設計の固定点 [3159db2](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/3159db2c92811d0dee48d679cd0882130c564ed8)、[22頁PDF](../../review/revision-4/Futaiwa-09.1-02-trunk-120.pdf)、[全レビュー項目](../../review/revision-4/README.md)。JARはローカルの `build/libs` と専用ゲームディレクトリの `mods` に配置。GitHubから復元する手順は下記。

## 同じJARで比較する

標準は成木5本の接続案、葉M、地表3区間の仕上げ。起動時のJVM引数で各項目を独立に選べる。セーブ内の成長・採用状態を書き換える操作は不要。

| 対象 | 起動時の選択 | 採用時に見ること |
|---|---|---|
| 成木の木部 | `-Dliferp.wood=original` ／ `joined` ／ `widths` | joined は T044-079、T042-092、T058-080、T056-071、T087-075 の追加骨格と共有断面。12段の側面をつなぎ、梢の先だけを閉じる。元の上部二節と旧延長軸を置換。旧梢のくびれ、側枝の膨らみ、樹皮の縦方向、根張りと全高を見る。[14–18頁の個体別画像](../../review/revision-4/images) |
| 幹径 | `-Dliferp.wood=widths -Dliferp.leaves=A` | 伸長を外した同じ骨格で T039-082 が細身、T044-084 が中太、T044-079 が太幹。幹・根・主枝の寸法と枝先の位置、林縁での見え方を比較する。太幹と伸長を重ねる候補は保留。[19–20頁の寸法](../../review/revision-4/DESIGN.md)・[林縁の前](../../review/revision-4/images/edge-before.png)・[後](../../review/revision-4/images/edge-after.png) |
| 葉の厚み | `-Dliferp.leaves=A` ／ `M` ／ `H` | 1–3頁と同じ比較では全列 `-Dliferp.wood=original`。枝の内側へAの葉群を加え、元のUV・材ID・透過を継承。Mは1,192枝先、94,174三角面増。HはMにさらに96,666面を加える。林内の空の隙間と谷の抜けを選ぶ。[地上・見上げ・俯瞰の同視点画像](../../review/revision-3/images) |
| 表面のつながり | 通常 ／ `-Dliferp.originalSurface=true` | 斜面・道肩・林縁の変更マスクを1/16 mで収録。既存の短草・草・土の材をサンプルする。岩縁の苔は弱く混ぜる。画面での色と強さは試遊で選ぶ。[地点図](../../review/revision-2/images/overview.png)・[3地点の通常画と寄り](../../review/revision-3/README.md) |

## 照合結果

| 試験 | 結果 | 証拠と範囲 |
|---|---|---|
| ビルド・JAR読戻し | 合格 | 固定JDKでGradle build成功。JARのZIP検査、80バイトの頂点ストライド、物理法線・UV、既存39材とアルファを照合。[採用資産のSHA](adopted-check.json) |
| 幹の接続・径・樹皮UV | 合格（数値と無地の設計視点） | 5本の木部全頂点が14–18頁の形状と一致。12段の共有四隅と帯のUVを頂点単位で比較。太さを変えた面は元の樹皮の幅当たりUVを照合。正面・斜めの全体と寄り40枚、幹径6枚をJARの案と設計の比較元から再描画し、参照PNGとの画素差を記録。通常材で回り込んだ見え方は実機待ち。[46画像の比較結果](review-check.json) |
| A／M／Hと既存植生 | 合格（データ） | 追加葉の位置・回転法線・UV・材・色を元の葉群と照合。Aの別配列、Cの草花・所有株・発育段階・配置、T076-121の根元JおよびT029-077を含む対象外の木部を元配列のSHAで確認。[読戻し](adopted-check.json) |
| 地表・支持面・流路 | 合格（データ） | 斜面2,145、道肩2,314、林縁2,569画素。道芯・水域・保護マスク上に変更なし。前候補と地形・水メッシュ・四隅高・水位・歩行補正クラスをバイト比較。経路75.6942827 m、落差20.6455126 m。衝突近似の全域最大5.6641 cm、道から1.5 m以内は最大1.7467 cm。既存の近似と観察保留を引き継ぐ。[位置と符号](../../../../09.1-01/futaiwa/trial/collision.json) |
| 選択枠の線 | 合格（単体） | 採用の32×256×32支持形状から、同じ形状を続けて指す場合の辺を再利用。バニラと全端点・順序を照合し、充填形状12辺・段差6,147辺・外縁18辺が初回と再取得で一致。歩行・レイ用の形状は共通。時間短縮量と急落の原因は未測定。 |
| ソロの準備・再作成の取消 | 合格（保存ファイル） | 元の試験セーブ68ファイルを照合。コピーの変更は level.dat と既存ソロ所有者のプレイヤーデータのみ。尾根 X16.50 / Y85.4375 / Z43.50、飛行OFF、冒険、コマンドOFF。一度作ったコピーへの再実行は上書き前に終了。 |
| ソロ起動・尾根からの往復・途中保存と再入場・専用サーバー | 未実施 | 異音を報告したPCが作業機のためゲームを起動せず、正常な別PCでの実行記録は未取得。前候補の実機ログは[旧試験](../README.md)に保存。 |
| 波状帯・倒木・踏み跡4状態 | 未確認 | 元の波状帯は設計プレビュー未再現。倒木の抜けは元個体ID未特定。踏み跡の未通行／一度／反復／回復は静的設計を継承し、遷移と保存後の復元は未検証。 |
| 足元FPS・模様と遅延の同時発生 | 未実施 | 基準PC未確定。提示間隔・GPU時間・動画の生ログなし。p50／p95／p99／最大、旧版比、目標120 FPSはいずれも未判定。 |

## セーブとJARの再現

このクローンの一人用ゲームディレクトリは `run/revision4-solo`。通常レビュー用は `saves/Futaiwa-09102-R4`。正常なPCでこのディレクトリを使い、NeoForgeの一人用から当該ワールドを選ぶ。オートジャンプOFF・FOV 70°。尾根→乾いた棚→尾根を通常歩行し、曲がり角の両方向、路肩の1秒停止、平らな砂利、途中で保存した位置への再入場を記録する。ゲーム中に座標を戻す機能は追加していない。

別クローンでの復元は[既存の固定依存関係とLinuxでのC生成](../README.md#採用元生成と再検算)と[GitHubだけでの形状復元](../../joins-base/README.md)を使用する。地形用Pythonは `tools/futaiwa/requirements.txt`、画像照合には同じ環境に `numba==0.63.1` と `llvmlite==0.46.0`、セーブ複製には `nbtlib==2.0.4` を加える。このクローンでは次のコマンドで再検算できる。

```powershell
$env:JAVA_HOME = (Resolve-Path .work/jdk/jdk-25.0.5.1+2).Path
.\gradlew.bat '-PbasinPython=.work/venv/Scripts/python.exe' '-PmeadowPython=.work/vegetation-venv/Scripts/python.exe' '-PverifiedMeadow=.work/verified-meadow' build
$jar = 'build/libs/liferp-futaiwa-0.9.1-02-r4.1.jar'
Get-FileHash $jar -Algorithm SHA256
& .work/venv/Scripts/python.exe tools/futaiwa/check_vegetation_jar.py $jar
& .work/venv/Scripts/python.exe tools/futaiwa/check_review_jar.py $jar
& .work/venv/Scripts/python.exe tools/futaiwa/check_collision.py
```

停止中の専用元セーブ `run/vegetation-solo/saves/Futaiwa-09102-SP` を使う。空いている新規名へ `python tools/futaiwa/stage_solo.py <元セーブ> <新しいセーブ>`。通常のプレイ用ワールドは対象外。計測用には `--site flower-family` または `--site gravel` を付けて別々に作る。この2コピーはクリエイティブ、昼6000 tick・晴れ・時刻と天候の進行停止。各版の専用ゲームディレクトリに同じ複製を置き、追加MODは各版のLifeRP JAR一つにする。個人セーブと公式材を含む完成JARはローカルで扱う。

[性能試験の入力・独立切替・集計と未計測欄](PERFORMANCE.md)。けーくんによる部位別の採用と、正常な別PCでの性能の合格を別々に記入する。
