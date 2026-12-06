# 00　P0で使う開発環境と再参加の確認手順

最初の発注は[09.1-01「高台から川岸まで歩く」](specs/09.1-natural-environment.md)。このページは、Codexが地形を開くときと、雨の途中でその土地を再訪するときの技術メモ。実機確認はこれから。

| P0の工程 | 工程に含める確認 | 結果を残す場所 |
|---|---|---|
| [09.1-01　高台から川岸まで歩く](element-phases/09.md#step-09-1-01) | 採用した環境からJARをビルドする。同じJARを一人用と専用サーバーに導入し、追加RPなしで流域を開く。標準プレイヤーで高台・斜面・岸を歩き、観測地点の座標を記録する。技術項目は00-01。 | この地形のPRにコミット、JAR名・版・SHA-256、環境、起動手順とログ、試験セーブと歩いた経路を記録する。 |
| [09.1-07　雨の途中から観測を再開する](element-phases/09.md#step-09-1-07) | 同じ流域の川岸に目印を置く。一人用では保存終了してゲームを再起動し、専用サーバーでは退出・正常停止・再起動して再参加する。各世界の目印と地形が残り、同じ経過時刻の連続運転と水位が一致することを確かめる。技術項目は00-02。 | この観測のPRに保存前後の座標・同じ岸の画像・観測値を残す。片方の環境だけで差が出たら保存先、終了ログ、JARを照合する。 |

## 採用した開発環境

Minecraft Java Edition **26.1.2**、NeoForge **26.1.2.130**、JDK **25**。公式の26.1.2用テンプレートと同じGradle Wrapper 9.2.1・ModDevGradle 2.0.149を使う。版を選んだ理由、テンプレートの固定コミットと配布物は[版選定と比較](minecraft-version.md)を参照する。使った版と結果は実行したP0の枝番号に記録する。

## 旧作の再現に使う環境

旧 `codex/galaxy-survey-integration` の調査時HEADは `b163913e05f4edccda5716bb23ccce633d124ce0`。既知の `62350e8` の2コミット先だった。旧作の履歴は固定リンクで参照し、必要なコード・素材だけを対象フェーズごとに検討する。[調査時点のソース](https://github.com/mereep11001zzz-sketch/minecraft-rp-ecosystem-v2/tree/b163913e05f4edccda5716bb23ccce633d124ce0)

| 旧環境の構成 | 旧設定で確認した値 | 固定した参照元 |
|---|---|---|
| Minecraft Java Edition | 1.21.1 | [MODメタデータ](https://github.com/mereep11001zzz-sketch/minecraft-rp-ecosystem-v2/blob/b163913e05f4edccda5716bb23ccce633d124ce0/src/main/resources/META-INF/neoforge.mods.toml) |
| NeoForge | 21.1.235 | [依存宣言](https://github.com/mereep11001zzz-sketch/minecraft-rp-ecosystem-v2/blob/b163913e05f4edccda5716bb23ccce633d124ce0/build.gradle) |
| Java | JDK 21 | [ツールチェーン指定](https://github.com/mereep11001zzz-sketch/minecraft-rp-ecosystem-v2/blob/b163913e05f4edccda5716bb23ccce633d124ce0/build.gradle) |
| Gradle・開発プラグイン | Wrapper 9.3.0、NeoGradle UserDev 7.1.38 | [Wrapperと配布物のSHA-256](https://github.com/mereep11001zzz-sketch/minecraft-rp-ecosystem-v2/blob/b163913e05f4edccda5716bb23ccce633d124ce0/gradle/wrapper/gradle-wrapper.properties)／[プラグイン指定](https://github.com/mereep11001zzz-sketch/minecraft-rp-ecosystem-v2/blob/b163913e05f4edccda5716bb23ccce633d124ce0/build.gradle) |

今のJARはクリーンな作業ディレクトリからビルドする。Windowsは `gradlew.bat`、その他は `./gradlew` を使用する。旧作の専用サーバー再起動試験は過去の条件として参照できる。[旧製品の試験条件](https://github.com/mereep11001zzz-sketch/minecraft-rp-ecosystem-v2/blob/b163913e05f4edccda5716bb23ccce633d124ce0/qa/checkpoints/2026-11-26-legacy-census-wardrobe.md)
