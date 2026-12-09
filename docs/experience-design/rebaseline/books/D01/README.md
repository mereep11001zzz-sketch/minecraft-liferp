# 道から露岩・土・林縁を見る

[本文](book.html) ／ [差分原本](shelves.bbmodel) ／ [カメラ・配置・数値](scene.json)。岩と土の4メッシュを持つ編集レイヤー。保存A/Bは同じ地盤・草花C・樹木・水・光で並べる。新候補は未採用の旧閉体を表示から外し、新レイヤーを登録する。元地盤の材別の面と保護面はそのまま使う。

## 再現

リポジトリルートからPython、NumPy、SciPy、Matplotlib、Pillow、C++17で実行する。大きい配列と公式Minecraftの材は作業用ディレクトリだけに再現する。原本はBlockbenchで直接開ける。エディタに材を表示するときは既存の owner-reviews/supplement/d01-blockbench/materials ディレクトリで公式材を復元する。

    assets=build/nature-d01
    kit=docs/experience-design/owner-reviews/supplement/d01-blockbench
    book=docs/experience-design/rebaseline/books/D01
    python -B tools/futaiwa/prepare_meadow.py --out "$assets/adopted-meadow"
    python -B "$kit/material-kit.py" --out "$assets/materials"
    python -B docs/progress/09.1-02/futaiwa/materials/prepare_forest_materials.py --c-atlas "$assets/adopted-meadow/plant-rgba.npy" --out "$assets/atlas"
    python -B "$kit/flora/hydrate_flora_textures.py" --atlas "$assets/atlas/atlas.npy" --out "$assets/materials"
    python -B "$book/scene.py" --assets "$assets"
    python -B "$book/compare.py"

外周・凹部・底面を閉じ、向きの逆の共有辺を検査。土底と岩の凹部の底が接する。全4部品の包囲矩形と、採用路の離隔・C全株・J保護域・水域との重複を照合する。[道と株の原本監査](../../../owner-reviews/supplement/d01-blockbench/baseline-audit.md)。断面Nは新原本を、A/Bは保存済みcompact BBMODELを切る。岩礁の折線は旧試験地の上向き三角面と鉛直線の交点を0.25 m間隔で取り、高い方を使う。

Blockbench Web 5.2.4で開いた[画面](editor.png)と[要素・SHA照合](editor.json)は材未復元の白表示。材付き・無地の全景はモデルからのオフライン設計描画。Minecraft試遊・新案の採用は未確認。林縁の12入力はJと新規の11本。D03の同一木の成長証拠には使わない。
