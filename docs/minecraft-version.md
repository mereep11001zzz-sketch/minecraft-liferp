# LifeRPをどのMinecraftで開発するか

2026年12月6日（日本時間）、けーくんが **Minecraft Java Edition 26.1.2、NeoForge 26.1.2.130、JDK 25** をLifeRPの開発基準として採用。 一人が上着を試し、腕を上げ、着たまま再参加できる着替えの遊びを基準に選んだ。00で単体起動、P0で自然環境の描画・保存を確かめ、01.0で無地の素体、01.1でその素体に着せた上着をゲーム内で評価する。現時点の成果は配布状況の照合までで、LifeRPのビルド・実機試験・プレイ採用はこれから。

## ゲームの正式版とMODの対応

調査日の最新正式版は26.3。26.4はRelease Candidate 1で、Mojangの正式配信予告は12月8日。ゲーム本体・ローダー・個別MODは別々に公開されるため、以下では作者の配布ファイルに記載されたゲーム版と公開区分を確認した。[Mojangの26.3更新内容](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-3)／[Fabricのゲーム版一覧](https://meta.fabricmc.net/v2/versions/game)／[Mojangの配信日告知](https://www.minecraft.net/en-us/article/deep-freeze-official-release-date)

| Minecraft | 照合できたこと | LifeRPでの位置づけ |
|---|---|---|
| **26.1.2** | 公式NeoForge開発テンプレートがJDK 25に対応。Player Animation Library 1.2.10とGeckoLib 5.5.3にNeoForge向けReleaseがある。NeoForge開発元に26.1.xへ修正を移すための専用ラベルがある。 | 採用した開発基準。人物・上着を作り込む期間に同じ版で比較を続けやすい。 |
| **26.2** | 同じPlayer Animation Library 1.2.10がRelease。GeckoLibもNeoForge向けに配布されている。 | 身体アニメーションの条件は満たす。現行の01.1仕様に26.2固有の必須機能はなく、今回は26.1.2を先に試す。 |
| **26.3** | NeoForge・Fabric・Forgeが対応。GeckoLibにReleaseがある。11月28日のPlayer Animation Library 1.2.10はこのゲーム版向けのみ、上の二候補と異なりBeta。 | 最新正式版の比較対象。26.3以降に必要な機能が出たら、腕を上げたときの袖と通常距離の見た目を同じポーズで再検証する。 |
| **1.21.1** | 旧作を開発したJDK 21世代。大型MODの例では、Create作者が対応ゲーム版に1.21.1を掲載している。 | 旧作の挙動を再現する基準。Createとの同居が初回の必須条件に変われば再検討する。旧作のJARは版をまたいで流用せず、採用する素材・仕様を個別に照合する。 |
| **26.4 RC1** | 正式配信前のリリース候補。 | 正式配信と依存候補の対応後に再比較できる。00は今ある正式版で進められる。 |

身体用のPlayer Animation Libraryは、同じ作者・同じライブラリ版・同じ公開日でゲーム版ごとのRelease/Betaを比較できる。GeckoLibではブロックやアイテムなど別のアニメーションに使える配布物を照合した。いずれも候補で、導入はその機能を設計する回に決める。配布区分だけで袖のずれ、他プレイヤーへの同期、描画負荷までは判定できない。[身体用・26.1.2](https://www.curseforge.com/minecraft/mc-mods/player-animation-library/files/9866302)／[身体用・26.2と26.3の公開区分](https://www.curseforge.com/minecraft/mc-mods/player-animation-library/files/9866298)／[GeckoLibの作者配布一覧](https://www.curseforge.com/minecraft/mc-mods/geckolib/files/all?gameVersionTypeId=6&page=1&pageSize=20)／[Createの対応版](https://modrinth.com/mod/create)

26.1からゲーム本体はJava 25を要求する。26.1.xにはNeoForgeの修正移植先があり、MOD作者Twelve Iterationsも自身のMODでは26.1.xを長期保守の推奨系列に挙げている。保守期間は各作者が定める。LifeRPではこの実例と人物用の正式配布を合わせて、26.2・26.3より先に26.1.2を試すと判断した。[Mojangの技術変更](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-1)／[NeoForgeの修正移植ラベル](https://github.com/neoforged/NeoForge/labels?q=backport)／[Twelve Iterationsの対応方針](https://mods.twelveiterations.com/faq)

## ローダーと最初のビルド

26.3で確認できた配布例にはNeoForge 26.3.0.119、Fabric Loader 0.20.1、Forge 66.1.9がある。LifeRPは旧作の実装や試験記録と見比べやすく、候補の身体用ライブラリも使えるNeoForge一系統から始める。Robot RP・SF RP・Fantasy RPなど将来の追加MODは、遊びたい人が該当するLifeRP対応版を加える。LifeRP単体で起動・保存・再参加できることを毎回の基準にする。[NeoForgeの配布例](https://maven.neoforged.net/releases/net/neoforged/neoforge/26.3.0.119/)／[Fabricの26.3用ローダー](https://meta.fabricmc.net/v2/versions/loader/26.3)／[Forgeの26.3用推奨版](https://files.minecraftforge.net/net/minecraftforge/forge/index_26.3.html)

00を再現する出発点は公式の26.1.2用ModDevGradleテンプレートのコミット `aff516c`。この版に記載された組み合わせをそのまま試す。Minecraft **26.1.2**、NeoForge **26.1.2.130**、Java **25**、Gradle Wrapper **9.2.1**、ModDevGradle **2.0.149**。旧版の環境値は[フェーズ00の旧作照合表](bootstrap.md)に残した。[Minecraft・NeoForge指定](https://github.com/NeoForgeMDKs/MDK-26.1.2-ModDevGradle/blob/aff516c56094a94af08071e59c5370904ee5445d/gradle.properties)／[Java・開発プラグイン指定](https://github.com/NeoForgeMDKs/MDK-26.1.2-ModDevGradle/blob/aff516c56094a94af08071e59c5370904ee5445d/build.gradle)／[Wrapper指定](https://github.com/NeoForgeMDKs/MDK-26.1.2-ModDevGradle/blob/aff516c56094a94af08071e59c5370904ee5445d/gradle/wrapper/gradle-wrapper.properties)／[NeoForge配布物](https://maven.neoforged.net/releases/net/neoforged/neoforge/26.1.2.130/)

## 採用した開発基準を実機で検証する順番

1. **00で起動と保存を確かめる。** 追加RPなしで配布用JARをビルドする。一人用と専用サーバーの両方で同じ目印を保存・再起動・再参加して確認し、使ったJARと版を結び付ける。合格した環境をP0の流域（09.1）へ渡し、雨の前後と再参加を確認する。採用したビルドを01.0で引き継ぐ。
2. **01.0で一人の素体を確かめる。** 無地の人物を正面・側面・背面から見て、腕を上げて下ろしたときの輪郭と支点を同じモデル版で採用する。
3. **01.1で一人・一着の品質を確かめる。** 同じ人物・上着・光・距離で、腕を上げ下げしたときの肩、袖口、髪と襟を通常設定とLOWで見る。着替えの取消、確定、他者から見た姿、再参加後の着用を確認する。身体用ライブラリを試した場合は、その版と、採用した姿との違いを記録する。
4. **版を変える理由ができたときに比較する。** 必須のAPIやMODが採用版で使えない、または再現できる描画・同期・保存の不具合が版に由来する場合、該当する候補で同じ操作を試す。採用済みのセーブのコピー、同じ人物と撮影条件で改善と回帰を確認してから切り替える。新しい正式版の公開だけを理由に、制作中のフェーズを中断しない。
