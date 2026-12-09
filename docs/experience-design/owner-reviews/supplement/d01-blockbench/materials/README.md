# D01｜材の再現と境界の試験片

**設計採用待ち・実機未検証。** 公式 Minecraft Java 26.1.2 の画素を選択して使い、追加するのは役割が異なる3枚の二値マスクだけ。岩・土・砂の色や岩肌は描き直さない。採用済み草花C・根元J・道筋・歩行支持の原本は変更していない。

## 再生成

リポジトリのルートで、Python 3.11以降・NumPy・Pillowを使用する。

```sh
python docs/experience-design/owner-reviews/supplement/d01-blockbench/material-kit.py
```

手元の公式JARを使う場合は `--client-jar /path/to/26.1.2.jar` を付ける。未指定なら公式固定URLから一時取得し、SHA-1 `4e618f09a0c649dde3fdf829df443ce0b8831e65` を照合する。JARを全文展開せず、指定した22枚だけを読み出す。終了後に一時JARは破棄する。

`source16/` は取り出した公式PNG、`tiles-256/` はローカルで作る材PNG。これらは既存の画素原本保存方針に従いGit管理から除外する。コミット対象は生成器、マニフェスト、自作マスク、比較用の図。Minecraftの画像を独自制作物と表記しない。

## 尺度と材名

1ブロック=1m。元材16×16pxを16回ずつ反復し、256×256pxの1枚を16×16mに対応させる。Blockbenchの長さ1単位とUV1画素を対応させる。フィルタはnearest。面全体へ1枚を引き伸ばす操作はしない。

| 用途 | `tiles-256/` 内の材名（拡張子 `.png`） |
|---|---|
| 地表・道 | `dirt`, `coarse_dirt`, `dirt_path_top`, `grass_block_top`, `grass_block_side`, `grass_block_side_overlay`, `podzol_top` |
| 石・岸・土砂 | `stone`, `sand`, `gravel`, `mud`, `clay`, `basalt_side`, `basalt_top`, `tuff`, `andesite` |
| 木の尺度対照 | `oak_log`, `oak_log_top`, `spruce_log`, `spruce_log_top`, `oak_leaves`, `spruce_leaves` |
| 自作マスクによる接点比較 | `grass_soil_pocket`, `rock_soil_hard`, `path_trampling` |

草・オーク葉には固定比較tint `#91BD59`、トウヒ葉には `#619961` をRGB乗算し、アルファを保持する。この固定値は季節・D02気象・バイオームを新たに決めるものではない。他の材は元画素の色を保持する。草側面だけ、公式の側面とtint済みoverlayを重ねる。

## 3種類の境界

| 試験片 | 白いマスク領域 | 黒いマスク領域 | 判定する差 |
|---|---|---|---|
| `grass_soil_pocket` | 草地 | 土 | 草の舌状部分・土の開口・幅の違う移行帯 |
| `rock_soil_hard` | 石 | 土 | 露岩の硬い連続縁と土が入る裂け目。厚みと張出しは別に造形 |
| `path_trampling` | 残る草地 | 土の道 | 連続した通行域と、道端へ残る不連続な群 |

マスクは256×256px、値は0か255。合成は元材画素の選択であり、ぼかし、ノイズ、グラデーションを追加しない。自作マスクにはMinecraftの色画素を含めない。作者表記は各マスクのマニフェストに記録する。

境界はU=128px（8m）付近にある。例えば幅2m・奥行2mの接点を試すなら、UV領域をU=112〜144、V=112〜144とする。1m=16pxを守りながら、地形の接点へ方向と切出し範囲を合わせる。**世界全体や別立地へ同じ境界マスクを敷き詰めない。** 根や岩が土を受ける位置は、地形原本と接地断面で決める。

## 図と検証

- `material-reference-board.png`：20種類の実材を同倍率の3×3m窓で比較。1m立方体は尺度の模式図。
- `boundary-control-board.png`：同じ境界を幅1/2/4mで比較し、4mへ16画素を引き伸ばした不合格例を隣へ置く。各試験片の元材も3×3で並べる。
- `material-manifest.json`：JARのSHA-1/SHA-256、22元PNGのSHA-256、25出力PNGとRGBA画素列のSHA-256、マスク、tint、尺度、比較図のhashを記録。

生成時にJAR一致、全元材16×16px、元PNGのバイト保持、全出力256×256px、アルファ二値、元材画素の厳密選択を確認する。3Dモデルの斜面UV、境界の接合、地形の厚み、足浮き・埋まり、実機負荷はこの材だけでは検証できない。対応する原本・断面・実機試験票で別に判定する。
