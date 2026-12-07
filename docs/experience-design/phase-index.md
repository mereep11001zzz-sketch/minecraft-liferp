# 要素と親仕様から開発フェーズへ

[最終フェーズ表](phases.md) ／ [全要素台帳](inventory.md) ／ [親ごとの試験用現物と統合条件](parent-deps.md)。各要素は比較を採用する主な回に一度掲載。後続の回は同じ原本、入力、保存結果を繰り返し使う。親の代表場面は複数枝をまとめるため、要素の初回位置と一致しない場合がある。各要素から台帳の理由・直接前提・失敗・復帰を開ける。以下の親番号は全107件、個別要素リンクは全411件。

<a id="stage-1"></a>
## 1　一人と一つの土地

代表となる親仕様　[01.0](parent-deps.md#p-01-0)、[09.1](parent-deps.md#p-09-1)

| 分野 | この回に比較する要素 |
|---|---|
| 自然（4） | [流域](legacy/nature.md#e-3d1e816c4f) ／ [標高と高低差](legacy/nature.md#e-5a502058d0) ／ [斜面の傾斜](legacy/nature.md#e-21f58988cf) ／ [地形の起伏と谷筋](legacy/nature.md#e-275ec75601) |
| 身体・服（6） | [素体の輪郭](legacy/person.md#e-1a3cd6e990) ／ [肩の回転支点](legacy/person.md#e-623291b641) ／ [肘の回転支点](legacy/person.md#e-ce867f1660) ／ [胸郭と背中の厚み](legacy/person.md#e-bc982aed8f) ／ [腰と骨盤の輪郭](legacy/person.md#e-e24d0b92b2) ／ [股関節と膝の位置](legacy/person.md#e-bf49083987) |
| 実行・保存（4） | [LifeRPの配布JAR](legacy/runtime.md#e-8868ef1715) ／ [保存地点の目印](legacy/runtime.md#e-f8149a9bf5) ／ [既存テクスチャの素材参照](legacy/runtime.md#e-3ff413e258) ／ [フレーム時間と画面の引っ掛かり](legacy/runtime.md#e-06d02d3467) |
| 操作・表現（3） | [シルエットと用途の読みやすさ](legacy/experience.md#e-9e732bb80a) ／ [造形の比率と部品数](legacy/experience.md#e-872caa564e) ／ [色の段階と陰影の統一](legacy/experience.md#e-b83e326ff6) |
| 操作・仕事の追加（1） | [新規参加のロードが終わった瞬間に動く](new-elements.md#new-r18) |

<a id="stage-2"></a>
## 2　手が届き、相手と物が応じる

代表となる親仕様　[01.1](parent-deps.md#p-01-1)、[01.2](parent-deps.md#p-01-2)、[01.3](parent-deps.md#p-01-3)、[02.1](parent-deps.md#p-02-1)、[02.2](parent-deps.md#p-02-2)、[02.3](parent-deps.md#p-02-3)、[02.4](parent-deps.md#p-02-4)、[02.5](parent-deps.md#p-02-5)、[02.6](parent-deps.md#p-02-6)、[03.1](parent-deps.md#p-03-1)、[03.2](parent-deps.md#p-03-2)、[03.4](parent-deps.md#p-03-4)、[03.5](parent-deps.md#p-03-5)、[04.1](parent-deps.md#p-04-1)、[04.3](parent-deps.md#p-04-3)、[06.1](parent-deps.md#p-06-1)、[06.2](parent-deps.md#p-06-2)、[08.7](parent-deps.md#p-08-7)

| 分野 | この回に比較する要素 |
|---|---|
| 自然（7） | [地質](legacy/nature.md#e-b902247830) ／ [河川の水位](legacy/nature.md#e-bb0b6fcd3a) ／ [地域の気候](legacy/nature.md#e-8ce623e119) ／ [降雨と雨よけ](legacy/nature.md#e-216d0985b5) ／ [外気温](legacy/nature.md#e-96e89d7748) ／ [風向・風の強さ](legacy/nature.md#e-366d06c833) ／ [日照と日陰](legacy/nature.md#e-3c5ecf67dc) |
| 身体・服（33） | [肩幅](legacy/person.md#e-b30913fc40) ／ [腕の長さ](legacy/person.md#e-26fde382b4) ／ [胴回り](legacy/person.md#e-4be0f2ca90) ／ [顔の輪郭](legacy/person.md#e-45a21def46) ／ [肌色](legacy/person.md#e-53e68fbd8e) ／ [まぶたの形](legacy/person.md#e-abaca88402) ／ [前髪](legacy/person.md#e-83936ee0eb) ／ [後ろ髪](legacy/person.md#e-1d9b249e59) ／ [基礎服](legacy/person.md#e-35b86ad1c6) ／ [上着の袖](legacy/person.md#e-82139ef0fe) ／ [袖口](legacy/person.md#e-01b82eeca2) ／ [襟](legacy/person.md#e-156bcfbd4c) ／ [生地のUV](legacy/person.md#e-e607dcac9f) ／ [生地の画素密度](legacy/person.md#e-d0b73f4e55) ／ [着用スロット](legacy/person.md#e-85a2205492) ／ [試着プレビュー](legacy/person.md#e-077e4a9d68) ／ [衣服の個体ID](legacy/person.md#e-5bfac3abeb) ／ [衣服の所有者](legacy/person.md#e-b144ea04d6) ／ [足裏の接地](legacy/person.md#e-835a08b67c) ／ [歩幅](legacy/person.md#e-fd1bfbe7d8) ／ [視線](legacy/person.md#e-bb8d96e13e) ／ [まばたき](legacy/person.md#e-3b4614b6e4) ／ [呼吸](legacy/person.md#e-d4681055d6) ／ [口の動き](legacy/person.md#e-280a38babe) ／ [把持位置](legacy/person.md#e-ba6c465112) ／ [接触音](legacy/person.md#e-cd83b6e9db) ／ [腰と座面の接触](legacy/person.md#e-190f14ac69) ／ [座席の占有](legacy/person.md#e-1693751c40) ／ [品物の所在](legacy/person.md#e-b272373db2) ／ [荷物の仮置き](legacy/person.md#e-b9ddff1700) ／ [取る動作の順番](legacy/person.md#e-6e88b0d4fc) ／ [手の届く範囲](legacy/person.md#e-567026f00c) ／ [重力による落下と着地](legacy/person.md#e-72de0779d9) |
| 日常・学校（29） | [目撃の記憶](legacy/daily.md#e-7c99202cb2) ／ [伝聞の出所](legacy/daily.md#e-63b10e3713) ／ [質問の話題](legacy/daily.md#e-ee56d33364) ／ [話者の字幕](legacy/daily.md#e-48951de6bd) ／ [行動の代案](legacy/daily.md#e-37ace8d0a8) ／ [経験の反映](legacy/daily.md#e-b2c15b8daf) ／ [約束](legacy/daily.md#e-f8b5b736b8) ／ [欲求](legacy/daily.md#e-4b8a716d45) ／ [気分](legacy/daily.md#e-7c87d5ed72) ／ [価値観](legacy/daily.md#e-5cb27c6463) ／ [人物同士の関係](legacy/daily.md#e-7fa917379a) ／ [視覚と聴覚で分かる範囲](legacy/daily.md#e-e5a72489b2) ／ [候補住民の背景](legacy/daily.md#e-9ca2ae3328) ／ [生活時計](legacy/daily.md#e-e516996d59) ／ [寝床](legacy/daily.md#e-46fe45524e) ／ [家の収納](legacy/daily.md#e-982a9bfe8c) ／ [家庭の備蓄水](legacy/daily.md#e-161004c7b6) ／ [出来事への感情反応](legacy/daily.md#e-05edd5825c) ／ [喜び・達成感](legacy/daily.md#e-4ce68d99a4) ／ [怒り・いらだち](legacy/daily.md#e-0be0b2c74a) ／ [悲しみ・落胆](legacy/daily.md#e-0fc0a9aaf1) ／ [不安・安堵](legacy/daily.md#e-eff4881a09) ／ [楽しさ](legacy/daily.md#e-4436fd9f3d) ／ [性格による判断傾向](legacy/daily.md#e-4b1477b812) ／ [相手への信頼](legacy/daily.md#e-65fc56ef73) ／ [個人の評判と噂](legacy/daily.md#e-5e1eaf0286) ／ [眠気と休息](legacy/daily.md#e-12834f7cde) ／ [疲労と足運び](legacy/daily.md#e-5a0791e123) ／ [においと知覚](legacy/daily.md#e-fb3a46392b) |
| 素材・工房（6） | [工房の取付面](legacy/craft.md#e-ae4b7854a8) ／ [部材表](legacy/craft.md#e-379bba5b5f) ／ [歩道の段差](legacy/craft.md#e-8503dfb139) ／ [横断の待ち時間](legacy/craft.md#e-1701af4ec8) ／ [扉の蝶番](legacy/craft.md#e-731a446b73) ／ [扉の可動域](legacy/craft.md#e-37190637b7) |
| 事業・取引（1） | [部品の適合規格](legacy/trade.md#e-782ae66183) |
| 実行・保存（5） | [試着画面の入力復帰](legacy/runtime.md#e-86c7e332fd) ／ [LOW設定での衣服の輪郭](legacy/runtime.md#e-4655d11738) ／ [停止時刻からの再開](legacy/runtime.md#e-de06aad7a3) ／ [同時操作の競合解決](legacy/runtime.md#e-aa172a1b57) ／ [サーバー更新時間と入力の遅れ](legacy/runtime.md#e-1cec3e173b) |
| 操作・表現（9） | [日常動作のテンポ](legacy/experience.md#e-6d10c5feea) ／ [待つ間の過ごし方](legacy/experience.md#e-d197a862c9) ／ [無音でも分かる行動の結果](legacy/experience.md#e-31e18d0aa5) ／ [操作の割り当て変更](legacy/experience.md#e-a3597bdbf2) ／ [手元を隠さない操作表示](legacy/experience.md#e-35fe3be1fc) ／ [標識と文字の視認性](legacy/experience.md#e-8f5cc61628) ／ [動作と接触音の同期](legacy/experience.md#e-4253d102ba) ／ [材質と荷重で変わる足音](legacy/experience.md#e-98c1d91b8f) ／ [取り消せる編集操作](legacy/experience.md#e-b3b957dedf) |
| 操作・仕事の追加（3） | [押したまま近くの対象が替わる](new-elements.md#new-r01) ／ [操作途中で別モードに入って戻る](new-elements.md#new-r02) ／ [手の予備動作を見てから相手が品を動かす](new-elements.md#new-r03) |
| 人物と活動の追加（2） | [髪・裾の追従と姿勢の優先順位](new-elements.md#new-p06) ／ [失敗した選択を再評価する条件](new-elements.md#new-p12) |

<a id="stage-3"></a>
## 3　自分で始めて一日を暮らす

代表となる親仕様　[01.4](parent-deps.md#p-01-4)、[01.5](parent-deps.md#p-01-5)、[03.3](parent-deps.md#p-03-3)、[03.6](parent-deps.md#p-03-6)、[04.2](parent-deps.md#p-04-2)、[04.4](parent-deps.md#p-04-4)、[04.5](parent-deps.md#p-04-5)、[04.6](parent-deps.md#p-04-6)、[04.7](parent-deps.md#p-04-7)、[05.1](parent-deps.md#p-05-1)、[05.2](parent-deps.md#p-05-2)、[05.4](parent-deps.md#p-05-4)、[05.5](parent-deps.md#p-05-5)、[06.3](parent-deps.md#p-06-3)、[07.1](parent-deps.md#p-07-1)、[07.2](parent-deps.md#p-07-2)、[08.1](parent-deps.md#p-08-1)、[08.2](parent-deps.md#p-08-2)、[09.2](parent-deps.md#p-09-2)、[09.3](parent-deps.md#p-09-3)、[09.4](parent-deps.md#p-09-4)、[13.1](parent-deps.md#p-13-1)、[14.1](parent-deps.md#p-14-1)、[16.1](parent-deps.md#p-16-1)

| 分野 | この回に比較する要素 |
|---|---|
| 自然（12） | [作物の生育](legacy/nature.md#e-856853eb6a) ／ [動物の骨格](legacy/nature.md#e-c147afc51b) ／ [生息場所](legacy/nature.md#e-b674bdf45b) ／ [飼育当番](legacy/nature.md#e-bded2f78df) ／ [土壌の保水と根域](legacy/nature.md#e-f91bd47089) ／ [湿地と岸辺](legacy/nature.md#e-7f50d497e5) ／ [資源・鉱床の分布](legacy/nature.md#e-76cb58804e) ／ [季節と生物季節](legacy/nature.md#e-1efa3da639) ／ [天候の観測と予報](legacy/nature.md#e-95a6109d1d) ／ [空気の湿度](legacy/nature.md#e-f530f46a3c) ／ [微気候](legacy/nature.md#e-c04cfcc461) ／ [蒸発](legacy/nature.md#e-95fc09273e) |
| 身体・服（5） | [髪の結び位置](legacy/person.md#e-3e5d576694) ／ [身頃](legacy/person.md#e-3230fb68c3) ／ [フード](legacy/person.md#e-796c98ba5f) ／ [服の型紙](legacy/person.md#e-5a39ee44af) ／ [重ね順](legacy/person.md#e-7a88269530) |
| 日常・学校（24） | [音声入力の訂正](legacy/daily.md#e-e97fc1567e) ／ [地域の呼び名](legacy/daily.md#e-f79baed82f) ／ [開始時の人物割当](legacy/daily.md#e-76c96d637a) ／ [鍋の加熱](legacy/daily.md#e-d269371438) ／ [一人分の取り分](legacy/daily.md#e-e5ad55ca86) ／ [食卓の残り](legacy/daily.md#e-351a4e11c8) ／ [洗濯中の上着](legacy/daily.md#e-985bc9dbb3) ／ [家事の分担](legacy/daily.md#e-587b1f7aee) ／ [世帯の合意](legacy/daily.md#e-911de8269c) ／ [時間割](legacy/daily.md#e-9ea537dbc2) ／ [出欠](legacy/daily.md#e-e43b5c147d) ／ [実習課題](legacy/daily.md#e-782e17d304) ／ [住民の温冷感](legacy/daily.md#e-e6e2c8b597) ／ [衣服の保温と濡れ](legacy/daily.md#e-200ed22b69) ／ [料理の提供温度](legacy/daily.md#e-86410bddd1) ／ [親しさ・愛着](legacy/daily.md#e-dca0bfcc30) ／ [感情の見え方](legacy/daily.md#e-4e586c6fbf) ／ [空腹と満腹](legacy/daily.md#e-379e680e6d) ／ [喉の渇き](legacy/daily.md#e-0e788b612f) ／ [身体の清潔](legacy/daily.md#e-299d7b4fc9) ／ [負傷後の動作と生活復帰](legacy/daily.md#e-ceed14025f) ／ [食材の鮮度](legacy/daily.md#e-1eed6c1508) ／ [料理の仕上がり](legacy/daily.md#e-3d0e77e46a) ／ [味の好み](legacy/daily.md#e-891b4faefe) |
| 素材・工房（14） | [勤務記録](legacy/craft.md#e-80046a44a2) ／ [素材の加工面](legacy/craft.md#e-30c803eb18) ／ [端材](legacy/craft.md#e-d0fb7623a0) ／ [製造ロット](legacy/craft.md#e-1146fcb28e) ／ [木目の向き](legacy/craft.md#e-7f1e32fc6d) ／ [部材と完成品の質量](legacy/craft.md#e-fdc2b96e27) ／ [製品一個の製造原価](legacy/craft.md#e-6dc24c2e2e) ／ [通れない時の経路](legacy/craft.md#e-25a8c7b258) ／ [加工中の素材温度](legacy/craft.md#e-7d09a1a25e) ／ [熱の受け渡し量](legacy/craft.md#e-70bd90b0d1) ／ [素材の組成](legacy/craft.md#e-d3fbb2d554) ／ [摩耗の進み](legacy/craft.md#e-e8f835464c) ／ [破れと補修跡](legacy/craft.md#e-2794855434) ／ [工程途中での職人の引き継ぎ](legacy/craft.md#e-54a87ddfcb) |
| 事業・取引（7） | [売場の在庫](legacy/trade.md#e-3f30711dc3) ／ [会計の取引記録](legacy/trade.md#e-11abb2b42f) ／ [買えない理由の表示](legacy/trade.md#e-b63d16af30) ／ [店別の値札](legacy/trade.md#e-e67c87436b) ／ [売場の試着枠](legacy/trade.md#e-d0b4ff8d45) ／ [取り置き期限](legacy/trade.md#e-6f1436f134) ／ [店頭での品質比較](legacy/trade.md#e-57279820f7) |
| 競技・文化（5） | [ラリーの打点](legacy/culture.md#e-d8d0dc6042) ／ [得点表示](legacy/culture.md#e-097ac15763) ／ [サーブ権とローテーション](legacy/culture.md#e-b08b6b35d0) ／ [作品の版](legacy/culture.md#e-107f97cf97) ／ [作品の貸出記録](legacy/culture.md#e-23f946262a) |
| 街・公共（1） | [支援への同意](legacy/town.md#e-94f31a61cb) |
| 実行・保存（2） | [応答喪失後の再送](legacy/runtime.md#e-6ef10408f1) ／ [中断した作業の再開点](legacy/runtime.md#e-1fb5242ea8) |
| 操作・表現（7） | [今日やりたいことの発見](legacy/experience.md#e-34194fabea) ／ [行動の選択と結果の違い](legacy/experience.md#e-9dbda017ce) ／ [失敗理由と再試行の入口](legacy/experience.md#e-e838e8c8c2) ／ [役割を選び直す自由](legacy/experience.md#e-7d06a2c539) ／ [入力の腕前と人物の技能](legacy/experience.md#e-62ec0ab86e) ／ [文字と音声で同じ会話を選ぶ](legacy/experience.md#e-005f93fd22) ／ [初回に見える遊びと対応モード](legacy/experience.md#e-c315e6983c) |
| 操作・仕事の追加（3） | [休み方を変えた二人の一日を比較する](new-elements.md#new-r15) ／ [地図を閉じて看板と自分の状態だけで目的地に着く](new-elements.md#new-r16) ／ [待ち列を離れて戻り、呼ばれた順を知る](new-elements.md#new-r17) |
| 人物と活動の追加（13） | [開始時の世帯資源へのアクセス](new-elements.md#new-p01) ／ [候補の仮押さえと外見下書きの持ち帰り](new-elements.md#new-p02) ／ [横髪・分け目・装具の取付空間](new-elements.md#new-p03) ／ [年代・体格・服・接触位置の適合範囲](new-elements.md#new-p04) ／ [生成住民と手動編集の共通部位版](new-elements.md#new-p05) ／ [媒体をまたぐ同じ話題・参加者](new-elements.md#new-p07) ／ [伝言の到達と読了・返信権](new-elements.md#new-p08) ／ [遠方通話の継続・保留・不在着信](new-elements.md#new-p09) ／ [集合変更と参加者別の承諾](new-elements.md#new-p10) ／ [意味確認と未知入力の会話試験](new-elements.md#new-p11) ／ [遅刻者が途中から授業に入る入口](new-elements.md#new-p13) ／ [下校時の迎え・待ち合わせの引き渡し](new-elements.md#new-p16) ／ [試合終了から通常操作へ移る境界](new-elements.md#new-p18) |
| 暮らしと移動の追加（2） | [家族に夕食の代替材料を任せる](new-elements.md#new-w01) ／ [収穫日に売る分・種用・家で食べる分を分ける](new-elements.md#new-w14) |

<a id="stage-4"></a>
## 4　専門の遊びを選ぶ

代表となる親仕様　[05.3](parent-deps.md#p-05-3)、[06.4](parent-deps.md#p-06-4)、[06.5](parent-deps.md#p-06-5)、[07.3](parent-deps.md#p-07-3)、[07.4](parent-deps.md#p-07-4)、[07.5](parent-deps.md#p-07-5)、[08.3](parent-deps.md#p-08-3)、[08.4](parent-deps.md#p-08-4)、[08.5](parent-deps.md#p-08-5)、[08.6](parent-deps.md#p-08-6)、[09.5](parent-deps.md#p-09-5)、[09.6](parent-deps.md#p-09-6)、[09.7](parent-deps.md#p-09-7)、[10.1](parent-deps.md#p-10-1)、[10.2](parent-deps.md#p-10-2)、[10.5](parent-deps.md#p-10-5)、[11.1](parent-deps.md#p-11-1)、[11.3](parent-deps.md#p-11-3)、[11.4](parent-deps.md#p-11-4)、[11.5](parent-deps.md#p-11-5)、[11.10](parent-deps.md#p-11-10)、[12.1](parent-deps.md#p-12-1)、[12.2](parent-deps.md#p-12-2)、[12.4](parent-deps.md#p-12-4)、[13.2](parent-deps.md#p-13-2)、[13.3](parent-deps.md#p-13-3)、[13.4](parent-deps.md#p-13-4)、[13.5](parent-deps.md#p-13-5)、[13.6](parent-deps.md#p-13-6)、[13.7](parent-deps.md#p-13-7)、[14.2](parent-deps.md#p-14-2)、[14.3](parent-deps.md#p-14-3)、[14.4](parent-deps.md#p-14-4)、[15.1](parent-deps.md#p-15-1)、[15.2](parent-deps.md#p-15-2)、[15.3](parent-deps.md#p-15-3)、[16.3](parent-deps.md#p-16-3)

| 分野 | この回に比較する要素 |
|---|---|
| 自然（8） | [採取跡](legacy/nature.md#e-0c35e60c30) ／ [鼻の長さ](legacy/nature.md#e-17e8ea30ba) ／ [毛量](legacy/nature.md#e-6681bf0ffd) ／ [繁殖系統](legacy/nature.md#e-cf94826857) ／ [果樹の受粉](legacy/nature.md#e-10951399c3) ／ [地下水位](legacy/nature.md#e-975e6faa7f) ／ [降雪と積雪](legacy/nature.md#e-02c5e99301) ／ [凍結と融解](legacy/nature.md#e-fb8b277984) |
| 日常・学校（4） | [授業の委任](legacy/daily.md#e-b992f0435e) ／ [教材](legacy/daily.md#e-561129749a) ／ [進路希望](legacy/daily.md#e-631b1b49c8) ／ [補習日程](legacy/daily.md#e-0f18225b47) |
| 素材・工房（27） | [仕立ての注文票](legacy/craft.md#e-52d30ecd89) ／ [家具の見積](legacy/craft.md#e-b8fd6c39d4) ／ [改装の寸法図](legacy/craft.md#e-47f8d29c95) ／ [試作の比較記録](legacy/craft.md#e-34bda0b483) ／ [椅子の脚](legacy/craft.md#e-0ed50bc84f) ／ [横桟](legacy/craft.md#e-ad192073fc) ／ [座板](legacy/craft.md#e-f467a5f6c2) ／ [背板](legacy/craft.md#e-b336778b11) ／ [張地](legacy/craft.md#e-a98854425f) ／ [クッション](legacy/craft.md#e-37f608001a) ／ [座面高](legacy/craft.md#e-d743563d67) ／ [重心・支持と転倒](legacy/craft.md#e-e8828f65e8) ／ [基礎](legacy/craft.md#e-789ebecdb4) ／ [柱](legacy/craft.md#e-6d19ac2077) ／ [梁](legacy/craft.md#e-b4ac3dd1b2) ／ [床](legacy/craft.md#e-a30d8f6da6) ／ [壁の開口](legacy/craft.md#e-a0ffe71d67) ／ [屋根](legacy/craft.md#e-4a1ed14db3) ／ [窓](legacy/craft.md#e-2853730c1c) ／ [階段の納まり](legacy/craft.md#e-3f84dbc911) ／ [賃貸の鍵](legacy/craft.md#e-8ec441dd8a) ／ [横断待ちの再開位置](legacy/craft.md#e-2cc93c2ccb) ／ [上階への通路](legacy/craft.md#e-44bae608ab) ／ [搬入口](legacy/craft.md#e-90a4e13229) ／ [加工精度と寸法差](legacy/craft.md#e-398bc15ce8) ／ [表面の仕上がり](legacy/craft.md#e-050ae9cac4) ／ [研究で得た知識の伝授](legacy/craft.md#e-dccd48d15a) |
| 車・交通（12） | [車台](legacy/vehicles.md#e-bf969b171d) ／ [車軸](legacy/vehicles.md#e-ddf38d633f) ／ [前輪の操舵](legacy/vehicles.md#e-e72977aa01) ／ [ホイール](legacy/vehicles.md#e-ddec97c4a3) ／ [フェンダー](legacy/vehicles.md#e-3165b2f93b) ／ [車体外板](legacy/vehicles.md#e-6fc592c2be) ／ [車両座席](legacy/vehicles.md#e-c5da5e9d46) ／ [車の灯具](legacy/vehicles.md#e-147c688ca9) ／ [車体塗装](legacy/vehicles.md#e-0eaf89dd3c) ／ [デカール](legacy/vehicles.md#e-07928b2c13) ／ [駆動の接続](legacy/vehicles.md#e-fc210e4cd9) ／ [自転車の駐輪](legacy/vehicles.md#e-4e351d2234) |
| 事業・取引（6） | [返品の検品](legacy/trade.md#e-b814c1ff73) ／ [営業日程](legacy/trade.md#e-9993e0f267) ／ [仕入伝票](legacy/trade.md#e-6a476b8df4) ／ [家計口座と法人口座](legacy/trade.md#e-446e04ffbe) ／ [需給と補充の遅れ](legacy/trade.md#e-6264c9f604) ／ [車種の型式](legacy/trade.md#e-a496469296) |
| 競技・文化（18） | [サッカーのゴール面](legacy/culture.md#e-9d43fb6ff1) ／ [ピッチの境界線](legacy/culture.md#e-58e4fd8daa) ／ [バスケットのリング](legacy/culture.md#e-cf17d02f1a) ／ [野球の塁](legacy/culture.md#e-d0f3fff024) ／ [テニスの着地点](legacy/culture.md#e-43750020e2) ／ [競技用の装具](legacy/culture.md#e-ed0dc0dcd4) ／ [ドリブル中の保持状態](legacy/culture.md#e-9f742fe8e6) ／ [野球の攻守交代](legacy/culture.md#e-7e7f74a3fe) ／ [テニスのサービス順](legacy/culture.md#e-dc1b3b03a2) ／ [競技の参加・中止意思](legacy/culture.md#e-d8f5d5d286) ／ [大会の規則設定](legacy/culture.md#e-b00c1ccffd) ／ [大会の参加枠](legacy/culture.md#e-4e84a64b77) ／ [公演の会場割当](legacy/culture.md#e-bc0f06ad3a) ／ [公演の録音・撮影](legacy/culture.md#e-ab1f903667) ／ [記事の訂正版](legacy/culture.md#e-de2a506275) ／ [遊具の作動条件](legacy/culture.md#e-3b5882d646) ／ [公開遊具の利用権](legacy/culture.md#e-79b80edc03) ／ [評判と流行の伝わり方](legacy/culture.md#e-921200d3ff) |
| 街・公共（13） | [取水地点](legacy/town.md#e-0c2dee0d31) ／ [給水の受け口](legacy/town.md#e-18f9959bc3) ／ [電気の供給回路](legacy/town.md#e-a86876d35e) ／ [暖冷房・換気系統](legacy/town.md#e-e02835ff0a) ／ [燃料の供給系統](legacy/town.md#e-f8841e5531) ／ [通信回線の稼働状態](legacy/town.md#e-73b1d80233) ／ [排水の回収先](legacy/town.md#e-6623b96bd2) ／ [廃材の回収荷](legacy/town.md#e-940733ecbc) ／ [組織の役割](legacy/town.md#e-a239576237) ／ [室温と空調の届く範囲](legacy/town.md#e-a60ea296e2) ／ [結露と漏水](legacy/town.md#e-6ea7be17fc) ／ [壁・窓の断熱](legacy/town.md#e-596c6610fe) ／ [冷蔵庫内の温度](legacy/town.md#e-2fab1764b7) |
| 実行・保存（1） | [壁材の反復模様](legacy/runtime.md#e-72f0efa580) |
| 操作・表現（3） | [遊びの手応えと再挑戦](legacy/experience.md#e-5db2f8d59f) ／ [手動と委任の公平さ](legacy/experience.md#e-e0c306d68b) ／ [音の方向・距離・遮蔽](legacy/experience.md#e-92ba0d13c9) |
| 操作・仕事の追加（2） | [単発の見習いから専門工程を受ける](new-elements.md#new-r06) ／ [注文の一部だけ検収し、残りを手直しする](new-elements.md#new-r08) |
| 人物と活動の追加（10） | [授業の手動と自動で同一人物を占有](new-elements.md#new-p14) ／ [教員交代と返却待ちの課題](new-elements.md#new-p15) ／ [部活用具の返却と次の利用枠](new-elements.md#new-p17) ／ [競技中の交代と一球の継承](new-elements.md#new-p19) ／ [同意した架空対戦とアクセシブルな中止入力](new-elements.md#new-p20) ／ [試合時計と観客の途中入場](new-elements.md#new-p21) ／ [共同制作の同じ箇所を直した時の下書き](new-elements.md#new-p22) ／ [公演記録の公開範囲と撤収引継ぎ](new-elements.md#new-p23) ／ [訂正を読んだ人だけが覚え直す](new-elements.md#new-p24) ／ [公開遊具の停止後に退場して再開](new-elements.md#new-p25) |
| 暮らしと移動の追加（8） | [工具を持ったまま車に乗る](new-elements.md#new-w03) ／ [同じ木材を壁用にまとめ、補修や指定寸法の材を取り分ける](new-elements.md#new-w07) ／ [一本の長い棚板を選び、端材を別の棚に使う](new-elements.md#new-w08) ／ [住人と台車で改装前に実物大の部屋を試す](new-elements.md#new-w09) ／ [二人が一室の異なる箇所と同じ梁を同時に編集する](new-elements.md#new-w10) ／ [給水車から容器へ必要分だけ取り、共同水場から持ち帰る](new-elements.md#new-w12) ／ [雨で遅れた家族の迎えを別の人に頼む](new-elements.md#new-w13) ／ [囲いから離れた飼育動物を預かり先で見つけて返す](new-elements.md#new-w15) |
| 長期の遊びの追加（4） | [自分で音を鳴らし、友達・NPCと合奏する](new-elements.md#new-x01) ／ [同じ版木の旧版と新版で作品を刷り、別の家に飾る](new-elements.md#new-x02) ／ [自作の盤で手番・手札を持つ相手と遊ぶ](new-elements.md#new-x03) ／ [発明した電子遊具を停電・過負荷から再開する](new-elements.md#new-x04) |

<a id="stage-5"></a>
## 5　複数の暮らしが影響し合う

代表となる親仕様　[10.3](parent-deps.md#p-10-3)、[10.4](parent-deps.md#p-10-4)、[11.2](parent-deps.md#p-11-2)、[11.6](parent-deps.md#p-11-6)、[11.7](parent-deps.md#p-11-7)、[11.8](parent-deps.md#p-11-8)、[11.9](parent-deps.md#p-11-9)、[12.3](parent-deps.md#p-12-3)、[12.5](parent-deps.md#p-12-5)、[12.6](parent-deps.md#p-12-6)、[12.7](parent-deps.md#p-12-7)、[12.8](parent-deps.md#p-12-8)、[12.9](parent-deps.md#p-12-9)、[15.4](parent-deps.md#p-15-4)、[15.5](parent-deps.md#p-15-5)、[16.2](parent-deps.md#p-16-2)、[16.4](parent-deps.md#p-16-4)、[16.5](parent-deps.md#p-16-5)

| 分野 | この回に比較する要素 |
|---|---|
| 自然（1） | [海岸の潮位](legacy/nature.md#e-e493d31225) |
| 素材・工房（3） | [居住中の通路](legacy/craft.md#e-e6f8f71464) ／ [瓦礫片](legacy/craft.md#e-daacd3bbe6) ／ [部材の破損と残存性能](legacy/craft.md#e-37eb8a3899) |
| 車・交通（9） | [荷室](legacy/vehicles.md#e-ac65390c0d) ／ [路面の摩擦と制動距離](legacy/vehicles.md#e-6eb2766a29) ／ [荷下ろし](legacy/vehicles.md#e-481c58c6a7) ／ [停留所](legacy/vehicles.md#e-b65f22a5fb) ／ [列車の乗換](legacy/vehicles.md#e-52184f8146) ／ [船着場の係留点](legacy/vehicles.md#e-fb58cf1681) ／ [預け手荷物](legacy/vehicles.md#e-83acda5ef0) ／ [宿泊振替](legacy/vehicles.md#e-b0108cea3c) ／ [船の浮力と喫水](legacy/vehicles.md#e-42b5811b73) |
| 事業・取引（13） | [従業員の権限](legacy/trade.md#e-7ad04d7312) ／ [支店間の移送](legacy/trade.md#e-e87115c6f7) ／ [返済期日](legacy/trade.md#e-69cd97abd3) ／ [客室割当](legacy/trade.md#e-5fe372b5d7) ／ [飲食店の注文票](legacy/trade.md#e-38d46423d6) ／ [回収対象リスト](legacy/trade.md#e-50b7dbd9d1) ／ [ブランドの共通意匠](legacy/trade.md#e-82a11b9ef0) ／ [補修部品の部番](legacy/trade.md#e-1ded3683d4) ／ [製品の年式](legacy/trade.md#e-491bf457cc) ／ [製造不良と保証](legacy/trade.md#e-bf73d594e9) ／ [接客・提供の品質](legacy/trade.md#e-223c2a71bd) ／ [客室の清掃状態](legacy/trade.md#e-063694c107) ／ [ブランドの評判](legacy/trade.md#e-88e8281f20) |
| 街・公共（14） | [伝言の配達記録](legacy/town.md#e-433104e17a) ／ [災害の予兆](legacy/town.md#e-f9daf44d47) ／ [代替供給先](legacy/town.md#e-eb49f7c3b4) ／ [仮住居の割当](legacy/town.md#e-ab82d1ee52) ／ [街区の復旧状況](legacy/town.md#e-d74ed1058a) ／ [介助担当の引継ぎ](legacy/town.md#e-5bada9deda) ／ [工事の許可記録](legacy/town.md#e-6595c9a7be) ／ [公共予算の支出](legacy/town.md#e-1f14d2da62) ／ [事件の証言記録](legacy/town.md#e-be0aef3e15) ／ [預り品の返還](legacy/town.md#e-9d1f264738) ／ [処分への異議](legacy/town.md#e-789ff27dc8) ／ [浸水域と引き水](legacy/town.md#e-b3c23b3c7a) ／ [地盤の揺れと建物の支持](legacy/town.md#e-fd3293961b) ／ [局所火災と避難経路](legacy/town.md#e-c5354ad73e) |
| 実行・保存（3） | [不在中の活動報告](legacy/runtime.md#e-f00d662c20) ／ [遠方の更新頻度](legacy/runtime.md#e-d3abf84c57) ／ [負荷上限に達した時の受付](legacy/runtime.md#e-e445ff2c87) |
| 操作・仕事の追加（9） | [委任先の支出上限・有効期限を決める](new-elements.md#new-r04) ／ [判断待ちの仕事を翌日一件だけ引き取る](new-elements.md#new-r05) ／ [仲間と創業し、退職時に契約を引き継ぐ](new-elements.md#new-r07) ／ [途中退職・欠勤時の賃金を照合する](new-elements.md#new-r09) ／ [転売後の不良品を現所有者が窓口に持ち込む](new-elements.md#new-r10) ／ [貸出品や落とし物を特徴から受け取る](new-elements.md#new-r11) ／ [支援を取り消し、別担当と普通の生活へ戻る](new-elements.md#new-r12) ／ [行政の決裁と工事の利用開始を照らす](new-elements.md#new-r13) ／ [事件の訂正・異議で権限と生活を戻す](new-elements.md#new-r14) |
| 暮らしと移動の追加（10） | [停電中に弁当を別の冷蔵庫へ移す](new-elements.md#new-w02) ／ [荷を積んだ車が地区の境を越える](new-elements.md#new-w04) ／ [受取人のいない店へ荷を配送する](new-elements.md#new-w05) ／ [欠航時、先に着いた本人が遅れた手荷物を受け取る](new-elements.md#new-w06) ／ [留守の間に工事を進め、住みながら鍵と荷物を使う](new-elements.md#new-w11) ／ [家庭ごみ・工事廃材の回収を依頼し、混入物だけ持ち戻る](new-elements.md#new-w16) ／ [道路が開いても家族・預かり品・動物の復帰を別々に確かめる](new-elements.md#new-w17) ／ [雨漏りを拭き、修理後に同じ雨で再発を確かめる](new-elements.md#new-w19) ／ [複数人が同じ乗降口で台車を押し、席と通路を譲る](new-elements.md#new-w20) ／ [修復後に借りた部品を返し、使える瓦礫を資材として回す](new-elements.md#new-w21) |
| 長期の遊びの追加（3） | [前便が遅れた時に折返し便を走らせる](new-elements.md#new-x05) ／ [充電や給油の途中で旅程を変える](new-elements.md#new-x06) ／ [別の工房が自作の補修法を試してから量産へ移す](new-elements.md#new-x09) |

<a id="stage-6"></a>
## 6　地域・不在・世代を越えて続く

代表となる親仕様　[17.1](parent-deps.md#p-17-1)、[17.2](parent-deps.md#p-17-2)、[17.3](parent-deps.md#p-17-3)、[17.4](parent-deps.md#p-17-4)、[18.1](parent-deps.md#p-18-1)、[18.2](parent-deps.md#p-18-2)、[18.3](parent-deps.md#p-18-3)

| 分野 | この回に比較する要素 |
|---|---|
| 街・公共（8） | [街の成立履歴](legacy/town.md#e-85e7dbc84c) ／ [施設の生成位置](legacy/town.md#e-57778d936b) ／ [住居と世帯の割当](legacy/town.md#e-a820e78395) ／ [地区別の通学・通勤経路](legacy/town.md#e-56c2eb10d8) ／ [代替施設への経路](legacy/town.md#e-7e907f1f0b) ／ [街並みの工法履歴](legacy/town.md#e-2cae91dd1c) ／ [産業変化後の空室](legacy/town.md#e-4424e02db8) ／ [産業変化後の客足](legacy/town.md#e-ee2591b6bf) |
| 実行・保存（4） | [引退による操作権の引渡し](legacy/runtime.md#e-09e7da5f88) ／ [世代を越す権利](legacy/runtime.md#e-8e5de6cfb8) ／ [セーブの版移行](legacy/runtime.md#e-47e2c8cea9) ／ [長時間利用時のメモリ](legacy/runtime.md#e-21ee78588e) |
| 操作・表現（1） | [プレイヤー不在の街への再参加](legacy/experience.md#e-4199e51433) |
| 操作・仕事の追加（3） | [集中・分散・同時通話で同じ約束を守る](new-elements.md#new-r19) ／ [旧記録に存在しない情報を更新後に見分ける](new-elements.md#new-r20) ／ [閉店・引退時に未納品と作品の権利を承継する](new-elements.md#new-r21) |
| 暮らしと移動の追加（1） | [同じ気候の二地区で通学・通院・配送先を探す](new-elements.md#new-w18) |
| 長期の遊びの追加（3） | [旧住所宛の郵便を転送し、封入した作品を本人が受け取る](new-elements.md#new-x07) ／ [秋に落葉を集めた二地点を翌季に訪れる](new-elements.md#new-x08) ／ [引退して別の住民として入り、預かり品を元の持ち主へ戻す](new-elements.md#new-x10) |

<a id="stage-7"></a>
## 7　追加MODゼロの単体配布

代表となる親仕様　[18.4](parent-deps.md#p-18-4)

| 分野 | この回に比較する要素 |
|---|---|
| 実行・保存（2） | [追加MOD向けの対応版表示](legacy/runtime.md#e-91cd25d0c6) ／ [既存世界への導入確認](legacy/runtime.md#e-4cb816489c) |
