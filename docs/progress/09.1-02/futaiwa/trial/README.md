# 双岩沢・採用植生を歩く

候補は `build/libs/liferp-futaiwa-0.9.1-02.jar`。SHA-256 は `52614d2393de96bf6e6e1794c25fd61b8d12b3d74ea52b76bb06560b86f6fc22`。採用形状・材を組み込んだ実装は [2225075](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/22250752d51546291ef0718cbd71167e985e42fd)。今回ビルドしたソースは、観測用のファイル出力を含む [82506de](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/82506ded6530211522b5f5f8ebfdafc1074cbac0)。

## けーくんの試験セーブ

1. このPCでは一人用のゲームディレクトリが `D:\Life-RP\run\vegetation-solo`、セーブフォルダが `saves\Futaiwa-09102-SP`。同じ候補を使って保存・再起動を試した専用試験セーブを、停止後に複製した。候補JARはこのディレクトリの `mods` に配置済み。Minecraft Java 26.1.2、NeoForge 26.1.2.130、JDK 25 を使う。一人用 Quick Play はバックアップ確認まで到達した。この初回確認は本人の操作で進める。
2. 入場後に `/function liferp:ridge`。FOV 70°、一人称、オートジャンプOFFで尾根から土道を下る。明るい斜面 X43.60/Z50.50、道肩 X23.75/Z68.75 で立ち止まり、短い草・穂と裸地の境を見ながら歩き出す。
3. 林縁 X41.15/Z81.26 では草を越す花、蕾、低い株と木陰の土を見比べる。作業棚 X67.35/Z86.50 は既存の道の終点。T076-121 は道から36.18 m離れている。斜面下 X74.47/Z120.64 と木の側面 X75.27/Z124.02 の間を横に動き、三つの根、間に見える土、根先が地面に入る位置を追う。尾根へ戻るコマンドは同じ。

## 採用元・生成と再検算

地形と歩行は `e702fd8`／`dd9e57b`、植生の固定仕様は `ab42dcf`、GitHubの形状復元は `2e03425`、材は `e104253`。Linux で [GitHubの草花生成](https://github.com/mereep11001zzz-sketch/minecraft-liferp/actions/runs/47943831180)を実行し、Windows側で検算済みの生成物を使用した。Windows上で同じライブラリから直接生成した草・花は、株数と所有株IDが一致しても頂点のSHAが異なった。Windows生成物は候補から除外した。

1. Linux、Python 3.12、NumPy 2.3.5、SciPy 1.17.0 で `python tools/futaiwa/prepare_meadow.py --out build/adopted-meadow`。出力フォルダをWindowsへ複製する。このPCでは `.work/verified-meadow` にある。[形状の採用手順](../joins-base/README.md)・[材料生成の入力と照合値](../materials/README.md)
2. このクローンでは下記を PowerShell から実行する。ほかのクローンでは地形用 Python に `tools/futaiwa/requirements.txt`、材用 Python に NumPy 2.3.5、SciPy 1.17.0、Pillow 13.0.0 を用意し、パスを合わせる。Java は Temurin 25.0.5.1。公式クライアントの入力は材料生成器が SHA-1 を照合する。

   ```powershell
   $env:JAVA_HOME = (Resolve-Path '.work/jdk/jdk-25.0.5.1+2').Path
   .\gradlew.bat '-PbasinPython=.work/venv/Scripts/python.exe' '-PmeadowPython=.work/vegetation-venv/Scripts/python.exe' '-PverifiedMeadow=.work/verified-meadow' build
   .work/venv/Scripts/python.exe tools/futaiwa/check_vegetation_jar.py build/libs/liferp-futaiwa-0.9.1-02.jar
   Get-FileHash build/libs/liferp-futaiwa-0.9.1-02.jar -Algorithm SHA256
   ```

3. `prepareBasin` は親を18片から復元し、採用処理を実行する。347,388頂点の地形・遠景を元配列のSHAで選別し、旧区画内の植生を取り除く。各頂点の15 floatを保ち、旧GPU形式が使う物理法線とUVの5 floatを末尾に置く。各層64×64の216層を12列×18行に格納。描画と影に共通のシート・座標変換を使い、23–25の枝葉、旧草の面内グリッド、樹皮176–184、地表と林床のマスクを参照する。影は全バッファを一度の深度クリアで描く。
4. JAR 内 `assets/liferp/basin/vegetation/` の `*-owners.npy` で三角面から株IDへ、`plants.npz` の列名と `parent`・`stage`・`tall` で親群・花の状態へ戻れる。草・花の葉の付け根と茎の接合は [生成器](../meadow/plants/generate8.py)・[所有株別の検査](../meadow/plants/verify8.py)が示す。木の枝の親、付け根、根の断面は入力差分中の `f4` の `objects` にある。足元の素地は `land.mesh`、落葉・落枝は `floor.mesh` の材188–191、林床の分布は [floor7.py](../materials/floor7.py) から参照できる。Cの配置用踏圧は読み取り専用の生成入力。

## 試験別の結果

| 試験 | 結果と証拠 |
|---|---|
| 原本・JAR | 合格。7配列・地形遠景・株ID・親群と生育情報、使用材とマスクを含む216層の全RGBA・木部カットアウトが一致。旧草185–187を除いた林床は256,617頂点。Cの保護セル内・道芯内の頂点は草花とも0。[JARから読み戻したSHA](jar-verification.json)・[株と保護域](plants-check.json) |
| 入力差分・失敗・復旧 | 合格。所有株配列の試験コピーだけを1ビット変更すると Gradle が再実行し、期待SHAとの差でビルド停止。正しい入力に戻してビルド成功し、繰り返しは全5タスクが UP-TO-DATE。初期の描画パス内テクスチャ読み込みで生じた起動クラッシュも修正した。[ログ抜粋](runtime.log.txt) |
| 明るい斜面と道肩 | 固定視点で群れの縁、空いた踏み面、穂を観測。最終候補で道肩に安定して立てた。若株・分げつを歩きながら判別できるかは本人レビュー。[斜面](sunny.png)・[道肩](shoulder.png) |
| 林縁・林床 | 通常目線で明色の花弁、花床、背後の土道と木陰の樹皮を観測。広葉側のまとまった落葉と、針葉側の細い葉を同じ50°の下向き角で比較。未開花・蕾・低い花・高い花の全状態の目視識別は保留。[林縁](flower-family.png)・[広葉側](broad-floor.png)・[針葉側](needle-floor.png) |
| T076-121 | 斜面下・寄り・側面で、幹から分かれる根、間の土、斜面へ入る根先を観測。影と手前の草で隠れる角度もある。3本を移動中に追えるか、背景抜け・ちらつきは保留。T029-077の意図した露根は木部配列の一致を確認。約2.74 cmの空間の実機再計測は未実施。[斜面下](downhill.png)・[寄り](root-close.png)・[側面](root-side.png)・[通常立位](root-walking.png)・[T029-077](exposed-oak.png) |
| 地形・水・支持面・着地 | 地形四隅、水位、水面メッシュ、生成器・衝突・段差処理など12件を09.1-01 JARと全バイト照合。最終候補の棚と砂利の上に配置すると各6 tickの非接地を経て、前回と同じ足元Y64.792969、64.937500に着地。全種類のジャンプ・落下の判定は行っていない。[回帰照合](regression.json)・[棚](bank.png)・[砂利](gravel.png) |
| 保存・再開 | 専用サーバーとクライアントが同じ候補をロード。尾根で保存・サーバー停止・両側の再起動・再接続後にX16.50/Y85.437500/Z43.50で接地。[復帰画面](ridge-rejoined.png)・[実機tickログ](runtime-traces.zip) |
| 踏み跡4状態 | 未検証。既存ブランチで確認できる地表の静的な踏み跡・保護マスクを引き継いだ。通行回数・回復を保存して4状態を遷移させる実機実装は試験版のコードから確認できず、状態ごとの保存再開は合格に数えていない。 |
| ソロ・本人採用 | 一人用クライアント起動、専用試験セーブの読込み、バックアップ確認まで。Windowsの画面操作を停止しているため、確認後のソロ入場と本人試遊は保留。 |

最終候補の固定写真は960×540、通常立位・FOV 70°・オートジャンプOFF。地点への転送はサーバーコンソールから行った。Windows画面・ポインターを操作せず、計測用 JVM オプション `-Dliferp.trace=true -Dliferp.traceFrames=true` を使った。接地後にゲームディレクトリの `futaiwa-traces/frame.request` を作ると、ゲーム自身が現在の描画バッファを1枚書き出す。各写真にワールドtickと同tickの座標・足元Y・目Y・入力を結び付けた。[撮影条件・対応tick](stations.json)

旧材での途中試験（SHA先頭 `32fb731b`）の道肩では前進入力2区間の間に約8秒の間隔があり、停止後に再発進した。幹元の等速24秒映像では横入力は1 tick、移動は約0.21 m。修正前の記録を最終材での横移動の合格には使っていない。[途中版の等速映像](intermediate/downhill.mp4)・[入力とフレーム時刻](intermediate/intermediate-trace.zip)
