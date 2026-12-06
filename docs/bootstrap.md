# 00　LifeRPを単体で起動する

**設計案・実機未実行。** 新リポジトリの最初の開発単位。00の発注を受けたCodexが独立した `main` から00用の作業ブランチを切る。成果は、テスト世界を起動し、保存して同じ地点へ戻れるLifeRPの配布用JAR一個。

実装は[00-01 単体起動](element-phases/00.md#step-00-01)、[00-02 目印の保存・再参加](element-phases/00.md#step-00-02)の順。二つがそろったビルドをP0の最初の地形へ引き継ぐ。

## 一つのJARで確かめる二つの経路

```mermaid
flowchart TD
    J["配布用JARをビルドし、版を記録"] --> S["一人用の新規世界に目印を置く"]
    J --> D["専用サーバーに参加して目印を置く"]
    S --> R["保存終了・ゲーム再起動・再参加"]
    D --> T["退出・サーバー正常停止・再起動・再参加"]
    R --> G["各世界の同じ地点で各目印を確認"]
    T --> G
```

どちらかで目印が消えた場合は、その環境の保存先・終了ログ・再開地点とJARを照合する。合格した側の記録を残し、修正が両方に影響する場合は両経路を再試験する。

## 採用した開発環境

Minecraft Java Edition **26.1.2**、NeoForge **26.1.2.130**、JDK **25**。公式の26.1.2用テンプレートと同じGradle Wrapper 9.2.1・ModDevGradle 2.0.149を使う。版を選んだ理由、テンプレートの固定コミットと配布物は[版選定と比較](minecraft-version.md)を参照する。00の実行結果を採用記録に残す。

## 旧作の再現に使う環境

旧 `codex/galaxy-survey-integration` の調査時HEADは `b163913e05f4edccda5716bb23ccce633d124ce0`。既知の `62350e8` の2コミット先だった。旧作の履歴は固定リンクで参照し、必要なコード・素材だけを対象フェーズごとに検討する。[調査時点のソース](https://github.com/mereep11001zzz-sketch/minecraft-rp-ecosystem-v2/tree/b163913e05f4edccda5716bb23ccce633d124ce0)

| 旧環境の構成 | 旧設定で確認した値 | 固定した参照元 |
|---|---|---|
| Minecraft Java Edition | 1.21.1 | [MODメタデータ](https://github.com/mereep11001zzz-sketch/minecraft-rp-ecosystem-v2/blob/b163913e05f4edccda5716bb23ccce633d124ce0/src/main/resources/META-INF/neoforge.mods.toml) |
| NeoForge | 21.1.235 | [依存宣言](https://github.com/mereep11001zzz-sketch/minecraft-rp-ecosystem-v2/blob/b163913e05f4edccda5716bb23ccce633d124ce0/build.gradle) |
| Java | JDK 21 | [ツールチェーン指定](https://github.com/mereep11001zzz-sketch/minecraft-rp-ecosystem-v2/blob/b163913e05f4edccda5716bb23ccce633d124ce0/build.gradle) |
| Gradle・開発プラグイン | Wrapper 9.3.0、NeoGradle UserDev 7.1.38 | [Wrapperと配布物のSHA-256](https://github.com/mereep11001zzz-sketch/minecraft-rp-ecosystem-v2/blob/b163913e05f4edccda5716bb23ccce633d124ce0/gradle/wrapper/gradle-wrapper.properties)／[プラグイン指定](https://github.com/mereep11001zzz-sketch/minecraft-rp-ecosystem-v2/blob/b163913e05f4edccda5716bb23ccce633d124ce0/build.gradle) |

00は採用した26.1.2の環境で、クリーンな作業ディレクトリから依存解決・ビルド・実配布JAR導入を検証する。Windowsは `gradlew.bat`、その他は `./gradlew` を使用する。旧チェックポイントには当時の製品版に対する専用サーバー再起動試験がある。新JARの互換性と起動結果は00で別途記録する。[旧製品の試験条件](https://github.com/mereep11001zzz-sketch/minecraft-rp-ecosystem-v2/blob/b163913e05f4edccda5716bb23ccce633d124ce0/qa/checkpoints/2026-11-26-legacy-census-wardrobe.md)

## 00の採用と合格

1. **対象の固定。** 初回の技術確認は「LifeRPの導入・一人用／専用サーバーの開始・保存・再開」。ゲーム内のMOD一覧に表示する名称と、P0から使う試験世界への入り方を記録する。
2. **ビルド。** JDK・Wrapperの実行版を記録し、新しい作業ツリーで配布用JARを生成する。コマンド、終了結果、作業コミット、配布JARの名前とSHA-256を残す。
3. **一人用の実導入。** クリーンなMinecraft＋NeoForge環境へJARを配置する。追加RPがゼロの状態で一覧にLifeRPと対象版が表示される。新規世界に入り、座標と目印を残して保存終了する。ゲームを終了して再起動し、同じ世界と目印を確認する。
4. **専用サーバーの実導入。** 同じJARを専用サーバーにも配置し、クライアントから参加する。目印をもう一つ置き、退出、サーバーの正常停止、再起動、再参加を順に実行する。目印と世界が保持され、接続やロードに失敗しないことを記録する。
5. **採否。** 導入環境・再現手順・起動ログ・ゲーム内一覧と再開地点の画面・未確認箇所をPRに添える。失敗は対象の手順から修正して再試験する。合格したJARとコミットを09.1の実装の出発点として固定する。

## P0の流域への受け渡し

00の環境と合格ビルドを[P0の自然環境（09.1）](specs/09.1-natural-environment.md)へ渡す。新たな流域を試すときは試験世界を複製し、00の目印に戻る試験も再現できるようにする。P0の流域を実機採用したら、そのビルドとセーブを[P1の人物制作](specs/01.0-natural-body.md)に引き継ぐ。
