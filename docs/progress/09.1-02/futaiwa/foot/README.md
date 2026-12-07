# T076-121 の幹元を再現する

採用形状は Foot 原本の修正版（撮影列 `R`）。比較列 `J` は修正前の形状。置換はこのマツ1本に限定する。[幹元の設計原本](Futaiwa-Foot-Design.md) ｜ [幹芯・3本の根の編集寸法](wood/model/dimensions.json) ｜ [頂点・面・置換範囲](wood/model/interval.json) ｜ [採用部の実頂点](wood/model/foot.npy)

全域のJ木部の頂点配列（SHA-256は [入力照合表](data/replay-inputs.json) の `full_parent_sha256`）で `[135588,135828)` の240行を `foot.npy` の1,398行に置き換える。旧80三角面が新466三角面になる。1本分の入力 `inputs/J-tree.npy` ではこの範囲は先頭240行。再生成したローカルの `interval.json` は1本分の行番号を使う。全域用の原本には上記のオフセットが入っている。マツの樹皮は既存材を使い、根の向きに沿うUVは採用形状に入っている。[元の造形記録](wood/幹元造形.md)

## 形状の照合

Python 3.11以降とNumPyを使用する。以下をリポジトリのルートから実行する。09.1-01の地形を一時コピーへ置き、入力3点のSHA-256を検査してから木部を再生成する。

```sh
workdir=$(mktemp -d)
cp -R docs/progress/09.1-02/futaiwa/foot "$workdir/foot"
cp docs/progress/09.1-01/futaiwa/terrain/basin.npz "$workdir/foot/inputs/basin.npz"
python "$workdir/foot/replay/foot.py" --out "$workdir/geometry"
```

`foot.npy`（幹芯と3本の根）と `body.npy`（木部全体）のSHA-256を原本と照合した。後者はこの手順で再生成できる。元の `basin.npz` は[09.1-01の地形](../../../09.1-01/futaiwa/terrain/basin.npz)と同一。全木の接合差分はこの1本の素材とは別に適用する。

斜面下と木の近くの通常目線を使う。立位の2視点は木から水平3.10 mと4.38 m、目高1.62 m。木は採用経路から36.18 m離れた位置にあり、道を付け替えず木の近くへ移って見る。幹から根に分かれ、土に消えるまでの輪郭と根の間に見える土を確認する。意図した露根 `T029-077` の途中の空間は残す。カメラ座標・比較像・断面・実測表は [Foot原本ZIP](https://chatgpt.com/library?file_id=libfile_833225e0a4b48191ba5062e00a89fabc&account_id=personal) の `capture/stations.json`・`photos/R/`・`qa/evidence/` を参照。
