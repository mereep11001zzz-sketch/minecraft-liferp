# 09.1-02 GitHubだけを使ったクリーン再現

- 検証元: `acdba8e549dea6e6e088f7e8ae1f38d140ed2481`。公開作業ブランチから新規に `git clone --depth 1` し、HEADの一致を確認。
- 実行環境: Linux、Python 3.12.16、NumPy 2.3.5、SciPy 1.17.0。新規チェックアウト内の `build/` 以外の原本・過去の作業フォルダ・ライブラリは参照していない。
- 手順: [作業ブランチだけで再現する3コマンド](../README.md#githubの作業ブランチだけで再現する)を順に実行し、すべて終了コード0。
- 親形状: GitHub内の18片を連結。ZIPのSHA-256 `55a8e2245363ded5ca219d6b047e7a58c4c56edee97c581c55576b5ec56a62b1` と5入力のSHA-256が一致。
- 採用資料: 草5,737株・花519株、所有株、材205〜215のRGBA、局所Rを再現。基礎Jと組み合わせた採用Rの `floor`・`flowers`・`grass`・`herbs`・`leaves`・`shrubs`・`wood` の7配列が `foot/photos/R/camera.json` のSHA-256と一致。
- 未検証: Minecraft用JARへの統合、描画・影・歩行の実機確認、ユーザーのプレイレビュー。
