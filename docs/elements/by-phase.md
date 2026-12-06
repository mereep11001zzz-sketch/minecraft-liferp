# 制作要素の主担当索引

[フェーズ別の開発台帳](../phase-register/README.md) · [要素の種類から探す](README.md) · [発注順と直接前提](../development-order.md)

334要素を、各要素を受け持つ親仕様の発注順に並べた。たとえば海岸の潮位は自然環境09.1に属するのでP0欄に載る。実際にどのフェーズで扱うか、どの場面で試すかは開発台帳で確認する。各要素名からは確認方法・組み合わせる仕様・追加設計案を引ける。

- [準備00　LifeRPを単体で起動する](#phase-00)（2要素）
- [P0　自然環境を歩いて確かめる](#phase-0)（21要素）
- [P1　一人の身体と持ち物](#phase-1)（39要素）
- [P2　家と店を歩いて往復する](#phase-2)（43要素）
- [P3　人物を選び、家庭で暮らす](#phase-3)（42要素）
- [P4　学び、働き、資源を育てる](#phase-4)（32要素）
- [P5　図面から家具・建物・車を作る](#phase-5)（52要素）
- [P6　店・企業と交通を運営する](#phase-6)（29要素）
- [P7　競技・公演・作品を共有する](#phase-7)（24要素）
- [P8　地域の設備・支援を復旧につなぐ](#phase-8)（28要素）
- [P9　成熟した二地区を生成する](#phase-9)（8要素）
- [P10　長期生活・更新・単体配布](#phase-10)（14要素）

<a id="phase-00"></a>
## 準備00　LifeRPを単体で起動する

- **[00　LifeRPを単体で起動する](../bootstrap.md)** · [実装する順番](../element-phases/00.md#unit-00)　[LifeRPの配布JAR](runtime.md#e-8868ef1715)、[保存地点の目印](runtime.md#e-f8149a9bf5)

<a id="phase-0"></a>
## P0　自然環境を歩いて確かめる

- **[09.1　一つの流域の自然環境を歩く](../development-order.md#u09-1)** · [実装する順番](../element-phases/09.md#unit-09-1)　[流域](nature.md#e-3d1e816c4f)、[地質](nature.md#e-b902247830)、[標高と高低差](nature.md#e-5a502058d0)、[斜面の傾斜](nature.md#e-21f58988cf)、[地形の起伏と谷筋](nature.md#e-275ec75601)、[河川の水位](nature.md#e-bb0b6fcd3a)、[海岸の潮位](nature.md#e-e493d31225)、[湿地と岸辺](nature.md#e-7f50d497e5)、[資源・鉱床の分布](nature.md#e-76cb58804e)、[地域の気候](nature.md#e-8ce623e119)、[季節と生物季節](nature.md#e-1efa3da639)、[天候の観測と予報](nature.md#e-95a6109d1d)、[降雨と雨よけ](nature.md#e-216d0985b5)、[降雪と積雪](nature.md#e-02c5e99301)、[外気温](nature.md#e-96e89d7748)、[風向・風の強さ](nature.md#e-366d06c833)、[空気の湿度](nature.md#e-f530f46a3c)、[日照と日陰](nature.md#e-3c5ecf67dc)、[微気候](nature.md#e-c04cfcc461)、[凍結と融解](nature.md#e-fb8b277984)、[蒸発](nature.md#e-95fc09273e)

<a id="phase-1"></a>
## P1　一人の身体と持ち物

- **[01.0　一人の自然な素体を実機で確かめる](../development-order.md#u01-0)** · [実装する順番](../element-phases/01.md#unit-01-0)　[素体の輪郭](person.md#e-1a3cd6e990)、[肩の回転支点](person.md#e-623291b641)、[肘の回転支点](person.md#e-ce867f1660)、[胸郭と背中の厚み](person.md#e-bc982aed8f)、[腰と骨盤の輪郭](person.md#e-e24d0b92b2)、[股関節と膝の位置](person.md#e-bf49083987)
- **[01.1　一人・一着を実機で着替える](../development-order.md#u01-1)** · [実装する順番](../element-phases/01.md#unit-01-1)　[基礎服](person.md#e-35b86ad1c6)、[上着の袖](person.md#e-82139ef0fe)、[袖口](person.md#e-01b82eeca2)、[襟](person.md#e-156bcfbd4c)、[生地のUV](person.md#e-e607dcac9f)、[生地の画素密度](person.md#e-d0b73f4e55)、[着用スロット](person.md#e-85a2205492)、[試着プレビュー](person.md#e-077e4a9d68)、[衣服の個体ID](person.md#e-5bfac3abeb)、[衣服の所有者](person.md#e-b144ea04d6)、[試着画面の入力復帰](runtime.md#e-86c7e332fd)、[既存テクスチャの素材参照](runtime.md#e-3ff413e258)、[LOW設定での衣服の輪郭](runtime.md#e-4655d11738)、[操作の割り当て変更](experience.md#e-a3597bdbf2)、[シルエットと用途の読みやすさ](experience.md#e-9e732bb80a)、[造形の比率と部品数](experience.md#e-872caa564e)、[色の段階と陰影の統一](experience.md#e-b83e326ff6)
- **[01.2　別体型にも同じ上着を着せる](../development-order.md#u01-2)** · [実装する順番](../element-phases/01.md#unit-01-2)　[肩幅](person.md#e-b30913fc40)、[腕の長さ](person.md#e-26fde382b4)、[胴回り](person.md#e-4be0f2ca90)
- **[02.1　歩いて止まり、振り向く](../development-order.md#u02-1)** · [実装する順番](../element-phases/02.md#unit-02-1)　[足裏の接地](person.md#e-835a08b67c)、[歩幅](person.md#e-fd1bfbe7d8)、[視線](person.md#e-bb8d96e13e)、[まばたき](person.md#e-3b4614b6e4)、[呼吸](person.md#e-d4681055d6)、[疲労と足運び](daily.md#e-5a0791e123)、[材質と荷重で変わる足音](experience.md#e-98c1d91b8f)
- **[02.2　品物を手に取り、収納する](../development-order.md#u02-2)** · [実装する順番](../element-phases/02.md#unit-02-2)　[品物の所在](person.md#e-b272373db2)、[重力による落下と着地](person.md#e-72de0779d9)、[手元を隠さない操作表示](experience.md#e-35fe3be1fc)
- **[02.3　椅子に座って立つ](../development-order.md#u02-3)** · [実装する順番](../element-phases/02.md#unit-02-3)　[腰と座面の接触](person.md#e-190f14ac69)、[座席の占有](person.md#e-1693751c40)、[同時操作の競合解決](runtime.md#e-aa172a1b57)

<a id="phase-2"></a>
## P2　家と店を歩いて往復する

- **[03.1　目撃した事実を記憶する](../development-order.md#u03-1)** · [実装する順番](../element-phases/03.md#unit-03-1)　[目撃の記憶](daily.md#e-7c99202cb2)、[伝聞の出所](daily.md#e-63b10e3713)、[視覚と聴覚で分かる範囲](daily.md#e-e5a72489b2)、[においと知覚](daily.md#e-fb3a46392b)
- **[03.2　相手を選んで質問する](../development-order.md#u03-2)** · [実装する順番](../element-phases/03.md#unit-03-2)　[口の動き](person.md#e-280a38babe)、[質問の話題](daily.md#e-ee56d33364)、[話者の字幕](daily.md#e-48951de6bd)、[個人の評判と噂](daily.md#e-5e1eaf0286)、[感情の見え方](daily.md#e-4e586c6fbf)
- **[03.4　予定が崩れた後の行動を選ぶ](../development-order.md#u03-4)** · [実装する順番](../element-phases/03.md#unit-03-4)　[行動の代案](daily.md#e-37ace8d0a8)、[経験の反映](daily.md#e-b2c15b8daf)、[欲求](daily.md#e-4b8a716d45)、[気分](daily.md#e-7c87d5ed72)、[価値観](daily.md#e-5cb27c6463)、[出来事への感情反応](daily.md#e-05edd5825c)、[喜び・達成感](daily.md#e-4ce68d99a4)、[怒り・いらだち](daily.md#e-0be0b2c74a)、[悲しみ・落胆](daily.md#e-0fc0a9aaf1)、[不安・安堵](daily.md#e-eff4881a09)、[性格による判断傾向](daily.md#e-4b1477b812)、[待つ間の過ごし方](experience.md#e-d197a862c9)
- **[04.1　一住戸で夜を過ごす](../development-order.md#u04-1)** · [実装する順番](../element-phases/04.md#unit-04-1)　[生活時計](daily.md#e-e516996d59)、[寝床](daily.md#e-46fe45524e)、[家の収納](daily.md#e-982a9bfe8c)、[家庭の備蓄水](daily.md#e-161004c7b6)、[住民の温冷感](daily.md#e-e6e2c8b597)、[楽しさ](daily.md#e-4436fd9f3d)、[眠気と休息](daily.md#e-12834f7cde)
- **[05.1　棚から選んで会計する](../development-order.md#u05-1)** · [実装する順番](../element-phases/05.md#unit-05-1)　[売場の在庫](trade.md#e-3f30711dc3)、[会計の取引記録](trade.md#e-11abb2b42f)、[応答喪失後の再送](runtime.md#e-6ef10408f1)
- **[05.2　買えない理由から選び直す](../development-order.md#u05-2)** · [実装する順番](../element-phases/05.md#unit-05-2)　[買えない理由の表示](trade.md#e-b63d16af30)、[行動の選択と結果の違い](experience.md#e-9dbda017ce)、[失敗理由と再試行の入口](experience.md#e-e838e8c8c2)
- **[06.1　道路と横断地点を歩く](../development-order.md#u06-1)** · [実装する順番](../element-phases/06.md#unit-06-1)　[歩道の段差](craft.md#e-8503dfb139)、[横断の待ち時間](craft.md#e-1701af4ec8)、[日常動作のテンポ](experience.md#e-6d10c5feea)、[標識と文字の視認性](experience.md#e-8f5cc61628)
- **[06.2　入口を開けて室内へ入る](../development-order.md#u06-2)** · [実装する順番](../element-phases/06.md#unit-06-2)　[扉の蝶番](craft.md#e-731a446b73)、[扉の可動域](craft.md#e-37190637b7)
- **[06.3　通れないときの経路を選ぶ](../development-order.md#u06-3)** · [実装する順番](../element-phases/06.md#unit-06-3)　[通れない時の経路](craft.md#e-25a8c7b258)
- **[06.4　往復中の街区を保存する](../development-order.md#u06-4)** · [実装する順番](../element-phases/06.md#unit-06-4)　[横断待ちの再開位置](craft.md#e-2cc93c2ccb)、[遊びの手応えと再挑戦](experience.md#e-5db2f8d59f)

<a id="phase-3"></a>
## P3　人物を選び、家庭で暮らす

- **[01.3　顔と髪の設定を保存する](../development-order.md#u01-3)** · [実装する順番](../element-phases/01.md#unit-01-3)　[顔の輪郭](person.md#e-45a21def46)、[肌色](person.md#e-53e68fbd8e)、[まぶたの形](person.md#e-abaca88402)、[前髪](person.md#e-83936ee0eb)、[後ろ髪](person.md#e-1d9b249e59)
- **[01.4　服の部位を編集して着回す](../development-order.md#u01-4)** · [実装する順番](../element-phases/01.md#unit-01-4)　[身頃](person.md#e-3230fb68c3)、[フード](person.md#e-796c98ba5f)、[服の型紙](person.md#e-5a39ee44af)、[重ね順](person.md#e-7a88269530)
- **[01.5　髪をほどき、結び直す](../development-order.md#u01-5)** · [実装する順番](../element-phases/01.md#unit-01-5)　[髪の結び位置](person.md#e-3e5d576694)
- **[02.4　道具を握って対象に使う](../development-order.md#u02-4)** · [実装する順番](../element-phases/02.md#unit-02-4)　[把持位置](person.md#e-ba6c465112)、[接触音](person.md#e-cd83b6e9db)、[無音でも分かる行動の結果](experience.md#e-31e18d0aa5)、[動作と接触音の同期](experience.md#e-4253d102ba)
- **[02.5　両手が塞がったまま頼まれる](../development-order.md#u02-5)** · [実装する順番](../element-phases/02.md#unit-02-5)　[荷物の仮置き](person.md#e-b9ddff1700)
- **[02.6　物を取る動作を自分で組む](../development-order.md#u02-6)** · [実装する順番](../element-phases/02.md#unit-02-6)　[取る動作の順番](person.md#e-6e88b0d4fc)、[手の届く範囲](person.md#e-567026f00c)
- **[03.5　約束を結び、断り、予定を変える](../development-order.md#u03-5)** · [実装する順番](../element-phases/03.md#unit-03-5)　[約束](daily.md#e-f8b5b736b8)、[人物同士の関係](daily.md#e-7fa917379a)、[相手への信頼](daily.md#e-65fc56ef73)
- **[03.6　現地の名前を調べる](../development-order.md#u03-6)** · [実装する順番](../element-phases/03.md#unit-03-6)　[地域の呼び名](daily.md#e-f79baed82f)
- **[03.3　音声から同じ会話を使う](../development-order.md#u03-3)** · [実装する順番](../element-phases/03.md#unit-03-3)　[音声入力の訂正](daily.md#e-e97fc1567e)、[文字と音声で同じ会話を選ぶ](experience.md#e-005f93fd22)
- **[04.5　一食を料理して残りをしまう](../development-order.md#u04-5)** · [実装する順番](../element-phases/04.md#unit-04-5)　[鍋の加熱](daily.md#e-d269371438)、[一人分の取り分](daily.md#e-e5ad55ca86)、[料理の提供温度](daily.md#e-86410bddd1)、[食材の鮮度](daily.md#e-1eed6c1508)、[料理の仕上がり](daily.md#e-3d0e77e46a)
- **[04.2　家族で食卓を使う](../development-order.md#u04-2)** · [実装する順番](../element-phases/04.md#unit-04-2)　[食卓の残り](daily.md#e-351a4e11c8)、[空腹と満腹](daily.md#e-379e680e6d)、[喉の渇き](daily.md#e-0e788b612f)、[味の好み](daily.md#e-891b4faefe)
- **[04.6　使った水と衣類を片付ける](../development-order.md#u04-6)** · [実装する順番](../element-phases/04.md#unit-04-6)　[洗濯中の上着](daily.md#e-985bc9dbb3)、[衣服の保温と濡れ](daily.md#e-200ed22b69)、[身体の清潔](daily.md#e-299d7b4fc9)、[破れと補修跡](craft.md#e-2794855434)
- **[04.7　二人で暮らし始める](../development-order.md#u04-7)** · [実装する順番](../element-phases/04.md#unit-04-7)　[家事の分担](daily.md#e-587b1f7aee)、[世帯の合意](daily.md#e-911de8269c)、[親しさ・愛着](daily.md#e-dca0bfcc30)
- **[04.3　質問から候補住民を比べる](../development-order.md#u04-3)** · [実装する順番](../element-phases/04.md#unit-04-3)　[候補住民の背景](daily.md#e-9ca2ae3328)
- **[04.4　候補を選び、容姿を整えて始める](../development-order.md#u04-4)** · [実装する順番](../element-phases/04.md#unit-04-4)　[開始時の人物割当](daily.md#e-76c96d637a)、[今日やりたいことの発見](experience.md#e-34194fabea)

<a id="phase-4"></a>
## P4　学び、働き、資源を育てる

- **[07.1　一日の時間割で登校する](../development-order.md#u07-1)** · [実装する順番](../element-phases/07.md#unit-07-1)　[時間割](daily.md#e-9ea537dbc2)
- **[07.2　一つの授業を手動で受ける](../development-order.md#u07-2)** · [実装する順番](../element-phases/07.md#unit-07-2)　[出欠](daily.md#e-e43b5c147d)、[実習課題](daily.md#e-782e17d304)、[入力の腕前と人物の技能](experience.md#e-62ec0ab86e)
- **[07.3　同じ授業を住民に任せる](../development-order.md#u07-3)** · [実装する順番](../element-phases/07.md#unit-07-3)　[授業の委任](daily.md#e-b992f0435e)、[手動と委任の公平さ](experience.md#e-e0c306d68b)
- **[07.4　教える側を遊ぶ](../development-order.md#u07-4)** · [実装する順番](../element-phases/07.md#unit-07-4)　[教材](daily.md#e-561129749a)
- **[07.5　次の進路を選ぶ](../development-order.md#u07-5)** · [実装する順番](../element-phases/07.md#unit-07-5)　[進路希望](daily.md#e-631b1b49c8)、[補習日程](daily.md#e-0f18225b47)
- **[08.1　一勤務を終えて賃金を受け取る](../development-order.md#u08-1)** · [実装する順番](../element-phases/08.md#unit-08-1)　[勤務記録](craft.md#e-80046a44a2)、[役割を選び直す自由](experience.md#e-7d06a2c539)
- **[08.2　受注した部材を加工する](../development-order.md#u08-2)** · [実装する順番](../element-phases/08.md#unit-08-2)　[素材の加工面](craft.md#e-30c803eb18)、[端材](craft.md#e-d0fb7623a0)、[製造ロット](craft.md#e-1146fcb28e)、[部材と完成品の質量](craft.md#e-fdc2b96e27)、[製品一個の製造原価](craft.md#e-6dc24c2e2e)、[加工中の素材温度](craft.md#e-7d09a1a25e)、[熱の受け渡し量](craft.md#e-70bd90b0d1)、[素材の組成](craft.md#e-d3fbb2d554)、[摩耗の進み](craft.md#e-e8f835464c)、[工程途中での職人の引き継ぎ](craft.md#e-54a87ddfcb)、[中断した作業の再開点](runtime.md#e-1fb5242ea8)
- **[09.2　一つの一次産品を収穫する](../development-order.md#u09-2)** · [実装する順番](../element-phases/09.md#unit-09-2)　[作物の生育](nature.md#e-856853eb6a)、[土壌の保水と根域](nature.md#e-f91bd47089)
- **[09.3　一種の野生動物を生息地で観察する](../development-order.md#u09-3)** · [実装する順番](../element-phases/09.md#unit-09-3)　[動物の骨格](nature.md#e-c147afc51b)、[生息場所](nature.md#e-b674bdf45b)
- **[09.4　一頭の飼育を引き受ける](../development-order.md#u09-4)** · [実装する順番](../element-phases/09.md#unit-09-4)　[飼育当番](nature.md#e-bded2f78df)
- **[09.5　ブリーダーが一組の親から子を育てる](../development-order.md#u09-5)** · [実装する順番](../element-phases/09.md#unit-09-5)　[鼻の長さ](nature.md#e-17e8ea30ba)、[毛量](nature.md#e-6681bf0ffd)、[繁殖系統](nature.md#e-cf94826857)
- **[09.6　果樹と花粉の移動を追う](../development-order.md#u09-6)** · [実装する順番](../element-phases/09.md#unit-09-6)　[果樹の受粉](nature.md#e-10951399c3)
- **[09.7　採取した土地を再訪する](../development-order.md#u09-7)** · [実装する順番](../element-phases/09.md#unit-09-7)　[採取跡](nature.md#e-0c35e60c30)

<a id="phase-5"></a>
## P5　図面から家具・建物・車を作る

- **[08.7　自作部材を図面に登録する](../development-order.md#u08-7)** · [実装する順番](../element-phases/08.md#unit-08-7)　[工房の取付面](craft.md#e-ae4b7854a8)、[部材表](craft.md#e-379bba5b5f)、[木目の向き](craft.md#e-7f1e32fc6d)、[部品の適合規格](trade.md#e-782ae66183)、[取り消せる編集操作](experience.md#e-b3b957dedf)
- **[08.3　服飾デザイナーの受注品を納める](../development-order.md#u08-3)** · [実装する順番](../element-phases/08.md#unit-08-3)　[仕立ての注文票](craft.md#e-52d30ecd89)
- **[08.4　家具の設計を依頼主に渡す](../development-order.md#u08-4)** · [実装する順番](../element-phases/08.md#unit-08-4)　[家具の見積](craft.md#e-b8fd6c39d4)、[張地](craft.md#e-a98854425f)、[座面高](craft.md#e-d743563d67)
- **[08.5　建物の改装図を納める](../development-order.md#u08-5)** · [実装する順番](../element-phases/08.md#unit-08-5)　[改装の寸法図](craft.md#e-47f8d29c95)、[屋根](craft.md#e-4a1ed14db3)、[窓](craft.md#e-2853730c1c)、[階段の納まり](craft.md#e-3f84dbc911)
- **[08.6　試作品を比較し改良法を伝える](../development-order.md#u08-6)** · [実装する順番](../element-phases/08.md#unit-08-6)　[試作の比較記録](craft.md#e-34bda0b483)、[加工精度と寸法差](craft.md#e-398bc15ce8)、[表面の仕上がり](craft.md#e-050ae9cac4)、[研究で得た知識の伝授](craft.md#e-dccd48d15a)
- **[06.5　上階の店と裏の搬入口へ歩く](../development-order.md#u06-5)** · [実装する順番](../element-phases/06.md#unit-06-5)　[上階への通路](craft.md#e-44bae608ab)、[搬入口](craft.md#e-90a4e13229)
- **[10.1　設計した家具を一脚製作・設置する](../development-order.md#u10-1)** · [実装する順番](../element-phases/10.md#unit-10-1)　[椅子の脚](craft.md#e-0ed50bc84f)、[横桟](craft.md#e-ad192073fc)、[座板](craft.md#e-f467a5f6c2)、[背板](craft.md#e-b336778b11)、[クッション](craft.md#e-37f608001a)、[重心・支持と転倒](craft.md#e-e8828f65e8)
- **[10.2　居室一室を施工する](../development-order.md#u10-2)** · [実装する順番](../element-phases/10.md#unit-10-2)　[基礎](craft.md#e-789ebecdb4)、[柱](craft.md#e-6d19ac2077)、[梁](craft.md#e-b4ac3dd1b2)、[床](craft.md#e-a30d8f6da6)、[壁の開口](craft.md#e-a0ffe71d67)、[壁・窓の断熱](town.md#e-596c6610fe)、[壁材の反復模様](runtime.md#e-72f0efa580)
- **[10.5　部屋の賃貸契約を結ぶ](../development-order.md#u10-5)** · [実装する順番](../element-phases/10.md#unit-10-5)　[賃貸の鍵](craft.md#e-8ec441dd8a)
- **[10.3　営業中または入居中の一室を改装する](../development-order.md#u10-3)** · [実装する順番](../element-phases/10.md#unit-10-3)　[居住中の通路](craft.md#e-e6f8f71464)
- **[10.4　破損した一区画を修復する](../development-order.md#u10-4)** · [実装する順番](../element-phases/10.md#unit-10-4)　[瓦礫片](craft.md#e-daacd3bbe6)、[部材の破損と残存性能](craft.md#e-37eb8a3899)、[地盤の揺れと建物の支持](town.md#e-fd3293961b)
- **[11.1　一台を運転・駐車する](../development-order.md#u11-1)** · [実装する順番](../element-phases/11.md#unit-11-1)　[前輪の操舵](vehicles.md#e-e72977aa01)、[車両座席](vehicles.md#e-c5da5e9d46)
- **[11.2　積荷を工房へ配送する](../development-order.md#u11-2)** · [実装する順番](../element-phases/11.md#unit-11-2)　[荷室](vehicles.md#e-ac65390c0d)、[路面の摩擦と制動距離](vehicles.md#e-6eb2766a29)、[荷下ろし](vehicles.md#e-481c58c6a7)
- **[11.3　一台の部品を交換して試走する](../development-order.md#u11-3)** · [実装する順番](../element-phases/11.md#unit-11-3)　[ホイール](vehicles.md#e-ddec97c4a3)、[車の灯具](vehicles.md#e-147c688ca9)
- **[11.4　車体の塗装を受注する](../development-order.md#u11-4)** · [実装する順番](../element-phases/11.md#unit-11-4)　[車体塗装](vehicles.md#e-0eaf89dd3c)、[デカール](vehicles.md#e-07928b2c13)
- **[11.10　車メーカーが別型式を生産する](../development-order.md#u11-10)** · [実装する順番](../element-phases/11.md#unit-11-10)　[車台](vehicles.md#e-bf969b171d)、[車軸](vehicles.md#e-ddf38d633f)、[フェンダー](vehicles.md#e-3165b2f93b)、[車体外板](vehicles.md#e-6fc592c2be)、[駆動の接続](vehicles.md#e-fc210e4cd9)、[車種の型式](trade.md#e-a496469296)

<a id="phase-6"></a>
## P6　店・企業と交通を運営する

- **[05.3　購入履歴から返品する](../development-order.md#u05-3)** · [実装する順番](../element-phases/05.md#unit-05-3)　[返品の検品](trade.md#e-b814c1ff73)
- **[05.4　同じ商品を店ごとに値付けする](../development-order.md#u05-4)** · [実装する順番](../element-phases/05.md#unit-05-4)　[店別の値札](trade.md#e-e67c87436b)、[店頭での品質比較](trade.md#e-57279820f7)
- **[05.5　試着と取り置きを使う](../development-order.md#u05-5)** · [実装する順番](../element-phases/05.md#unit-05-5)　[売場の試着枠](trade.md#e-d0b4ff8d45)、[取り置き期限](trade.md#e-6f1436f134)
- **[12.1　店を一日営業する](../development-order.md#u12-1)** · [実装する順番](../element-phases/12.md#unit-12-1)　[営業日程](trade.md#e-9993e0f267)、[ブランドの評判](trade.md#e-88e8281f20)
- **[12.2　欠品した一商品を発注する](../development-order.md#u12-2)** · [実装する順番](../element-phases/12.md#unit-12-2)　[仕入伝票](trade.md#e-6a476b8df4)、[需給と補充の遅れ](trade.md#e-6264c9f604)
- **[12.3　従業員を雇い営業を任せる](../development-order.md#u12-3)** · [実装する順番](../element-phases/12.md#unit-12-3)　[従業員の権限](trade.md#e-7ad04d7312)、[支店間の移送](trade.md#e-e87115c6f7)
- **[12.4　銀行口座から一件支払う](../development-order.md#u12-4)** · [実装する順番](../element-phases/12.md#unit-12-4)　[家計口座と法人口座](trade.md#e-446e04ffbe)
- **[12.5　収入を失った世帯が次の支払を組み直す](../development-order.md#u12-5)** · [実装する順番](../element-phases/12.md#unit-12-5)　[返済期日](trade.md#e-69cd97abd3)
- **[12.6　宿の一室を翌日の客に渡す](../development-order.md#u12-6)** · [実装する順番](../element-phases/12.md#unit-12-6)　[客室割当](trade.md#e-5fe372b5d7)、[客室の清掃状態](trade.md#e-063694c107)
- **[12.7　飲食店の一注文を閉じる](../development-order.md#u12-7)** · [実装する順番](../element-phases/12.md#unit-12-7)　[飲食店の注文票](trade.md#e-38d46423d6)、[接客・提供の品質](trade.md#e-223c2a71bd)
- **[12.8　製品の不良ロットを回収する](../development-order.md#u12-8)** · [実装する順番](../element-phases/12.md#unit-12-8)　[回収対象リスト](trade.md#e-50b7dbd9d1)、[製造不良と保証](trade.md#e-bf73d594e9)
- **[12.9　同じブランドの型式と補修部品を売る](../development-order.md#u12-9)** · [実装する順番](../element-phases/12.md#unit-12-9)　[ブランドの共通意匠](trade.md#e-82a11b9ef0)、[補修部品の部番](trade.md#e-1ded3683d4)、[製品の年式](trade.md#e-491bf457cc)
- **[11.5　自転車で近所を往復する](../development-order.md#u11-5)** · [実装する順番](../element-phases/11.md#unit-11-5)　[自転車の駐輪](vehicles.md#e-4e351d2234)
- **[11.6　バスに乗り遅れて次を選ぶ](../development-order.md#u11-6)** · [実装する順番](../element-phases/11.md#unit-11-6)　[停留所](vehicles.md#e-b65f22a5fb)
- **[11.7　駅で列車を乗り継ぐ](../development-order.md#u11-7)** · [実装する順番](../element-phases/11.md#unit-11-7)　[列車の乗換](vehicles.md#e-52184f8146)
- **[11.8　港から船で荷を運ぶ](../development-order.md#u11-8)** · [実装する順番](../element-phases/11.md#unit-11-8)　[船着場の係留点](vehicles.md#e-fb58cf1681)、[船の浮力と喫水](vehicles.md#e-42b5811b73)
- **[11.9　航空便で旅行する](../development-order.md#u11-9)** · [実装する順番](../element-phases/11.md#unit-11-9)　[預け手荷物](vehicles.md#e-83acda5ef0)、[宿泊振替](vehicles.md#e-b0108cea3c)

<a id="phase-7"></a>
## P7　競技・公演・作品を共有する

- **[13.1　一種目の一試合](../development-order.md#u13-1)** · [実装する順番](../element-phases/13.md#unit-13-1)　[ラリーの打点](culture.md#e-d8d0dc6042)、[得点表示](culture.md#e-097ac15763)、[サーブ権とローテーション](culture.md#e-b08b6b35d0)
- **[13.2　サッカーの一試合](../development-order.md#u13-2)** · [実装する順番](../element-phases/13.md#unit-13-2)　[サッカーのゴール面](culture.md#e-9d43fb6ff1)、[ピッチの境界線](culture.md#e-58e4fd8daa)
- **[13.3　バスケットボールの一試合](../development-order.md#u13-3)** · [実装する順番](../element-phases/13.md#unit-13-3)　[バスケットのリング](culture.md#e-cf17d02f1a)、[ドリブル中の保持状態](culture.md#e-9f742fe8e6)
- **[13.4　野球の一試合](../development-order.md#u13-4)** · [実装する順番](../element-phases/13.md#unit-13-4)　[野球の塁](culture.md#e-d0f3fff024)、[野球の攻守交代](culture.md#e-7e7f74a3fe)
- **[13.5　テニスの一試合](../development-order.md#u13-5)** · [実装する順番](../element-phases/13.md#unit-13-5)　[テニスの着地点](culture.md#e-43750020e2)、[テニスのサービス順](culture.md#e-dc1b3b03a2)
- **[13.6　対人・騎乗の競技](../development-order.md#u13-6)** · [実装する順番](../element-phases/13.md#unit-13-6)　[競技用の装具](culture.md#e-ed0dc0dcd4)、[競技の参加・中止意思](culture.md#e-d8f5d5d286)
- **[13.7　日常の運動と大会](../development-order.md#u13-7)** · [実装する順番](../element-phases/13.md#unit-13-7)　[大会の規則設定](culture.md#e-b00c1ccffd)、[大会の参加枠](culture.md#e-4e84a64b77)
- **[14.1　一つの作品の制作と貸出](../development-order.md#u14-1)** · [実装する順番](../element-phases/14.md#unit-14-1)　[作品の版](culture.md#e-107f97cf97)、[作品の貸出記録](culture.md#e-23f946262a)
- **[14.2　一つの公演](../development-order.md#u14-2)** · [実装する順番](../element-phases/14.md#unit-14-2)　[公演の会場割当](culture.md#e-bc0f06ad3a)、[公演の録音・撮影](culture.md#e-ab1f903667)、[音の方向・距離・遮蔽](experience.md#e-92ba0d13c9)
- **[14.3　一つの報道と訂正](../development-order.md#u14-3)** · [実装する順番](../element-phases/14.md#unit-14-3)　[記事の訂正版](culture.md#e-de2a506275)、[評判と流行の伝わり方](culture.md#e-921200d3ff)
- **[14.4　一つの動く遊具から公開](../development-order.md#u14-4)** · [実装する順番](../element-phases/14.md#unit-14-4)　[遊具の作動条件](culture.md#e-3b5882d646)、[公開遊具の利用権](culture.md#e-79b80edc03)

<a id="phase-8"></a>
## P8　地域の設備・支援を復旧につなぐ

- **[15.1　一軒へ水を届ける](../development-order.md#u15-1)** · [実装する順番](../element-phases/15.md#unit-15-1)　[地下水位](nature.md#e-975e6faa7f)、[取水地点](town.md#e-0c2dee0d31)、[給水の受け口](town.md#e-18f9959bc3)
- **[15.2　一回路を止めて直す](../development-order.md#u15-2)** · [実装する順番](../element-phases/15.md#unit-15-2)　[電気の供給回路](town.md#e-a86876d35e)、[暖冷房・換気系統](town.md#e-e02835ff0a)、[燃料の供給系統](town.md#e-f8841e5531)、[通信回線の稼働状態](town.md#e-73b1d80233)、[室温と空調の届く範囲](town.md#e-a60ea296e2)、[結露と漏水](town.md#e-6ea7be17fc)、[冷蔵庫内の温度](town.md#e-2fab1764b7)
- **[15.3　回収先まで片付ける](../development-order.md#u15-3)** · [実装する順番](../element-phases/15.md#unit-15-3)　[排水の回収先](town.md#e-6623b96bd2)、[廃材の回収荷](town.md#e-940733ecbc)
- **[15.5　通信が止まった街で伝言を届ける](../development-order.md#u15-5)** · [実装する順番](../element-phases/15.md#unit-15-5)　[伝言の配達記録](town.md#e-433104e17a)
- **[16.1　一件の支援と復帰](../development-order.md#u16-1)** · [実装する順番](../element-phases/16.md#unit-16-1)　[負傷後の動作と生活復帰](daily.md#e-ceed14025f)、[支援への同意](town.md#e-94f31a61cb)
- **[16.5　一人の介助を別の担当者に渡す](../development-order.md#u16-5)** · [実装する順番](../element-phases/16.md#unit-16-5)　[介助担当の引継ぎ](town.md#e-5bada9deda)
- **[16.3　一組織で役割を担う](../development-order.md#u16-3)** · [実装する順番](../element-phases/16.md#unit-16-3)　[組織の役割](town.md#e-a239576237)
- **[16.2　一件の行政サービス](../development-order.md#u16-2)** · [実装する順番](../element-phases/16.md#unit-16-2)　[工事の許可記録](town.md#e-6595c9a7be)、[公共予算の支出](town.md#e-1f14d2da62)
- **[16.4　一事件の通報と終結](../development-order.md#u16-4)** · [実装する順番](../element-phases/16.md#unit-16-4)　[事件の証言記録](town.md#e-be0aef3e15)、[預り品の返還](town.md#e-9d1f264738)、[処分への異議](town.md#e-789ff27dc8)
- **[15.4　一街区を復旧する](../development-order.md#u15-4)** · [実装する順番](../element-phases/15.md#unit-15-4)　[災害の予兆](town.md#e-f9daf44d47)、[代替供給先](town.md#e-eb49f7c3b4)、[仮住居の割当](town.md#e-ab82d1ee52)、[街区の復旧状況](town.md#e-d74ed1058a)、[浸水域と引き水](town.md#e-b3c23b3c7a)、[局所火災と避難経路](town.md#e-c5354ad73e)

<a id="phase-9"></a>
## P9　成熟した二地区を生成する

- **[17.1　生活圏を一つ生成](../development-order.md#u17-1)** · [実装する順番](../element-phases/17.md#unit-17-1)　[街の成立履歴](town.md#e-85e7dbc84c)、[施設の生成位置](town.md#e-57778d936b)、[住居と世帯の割当](town.md#e-a820e78395)
- **[17.2　異なる二地区を比べる](../development-order.md#u17-2)** · [実装する順番](../element-phases/17.md#unit-17-2)　[地区別の通学・通勤経路](town.md#e-56c2eb10d8)、[代替施設への経路](town.md#e-7e907f1f0b)
- **[17.3　街並みの世代を残す](../development-order.md#u17-3)** · [実装する順番](../element-phases/17.md#unit-17-3)　[街並みの工法履歴](town.md#e-2cae91dd1c)
- **[17.4　産業の変化を暮らしへ返す](../development-order.md#u17-4)** · [実装する順番](../element-phases/17.md#unit-17-4)　[産業変化後の空室](town.md#e-4424e02db8)、[産業変化後の客足](town.md#e-ee2591b6bf)

<a id="phase-10"></a>
## P10　長期生活・更新・単体配布

- **[18.1　稼働中の不在と停止後の復帰](../development-order.md#u18-1)** · [実装する順番](../element-phases/18.md#unit-18-1)　[不在中の活動報告](runtime.md#e-f00d662c20)、[停止時刻からの再開](runtime.md#e-de06aad7a3)、[プレイヤー不在の街への再参加](experience.md#e-4199e51433)
- **[18.2　引退・別居・世代を越えた継続](../development-order.md#u18-2)** · [実装する順番](../element-phases/18.md#unit-18-2)　[引退による操作権の引渡し](runtime.md#e-09e7da5f88)、[世代を越す権利](runtime.md#e-8e5de6cfb8)
- **[18.3　長期・多数・複数人で再現](../development-order.md#u18-3)** · [実装する順番](../element-phases/18.md#unit-18-3)　[遠方の更新頻度](runtime.md#e-d3abf84c57)、[セーブの版移行](runtime.md#e-47e2c8cea9)、[フレーム時間と画面の引っ掛かり](runtime.md#e-06d02d3467)、[サーバー更新時間と入力の遅れ](runtime.md#e-1cec3e173b)、[長時間利用時のメモリ](runtime.md#e-21ee78588e)、[負荷上限に達した時の受付](runtime.md#e-e445ff2c87)
- **[18.4　LifeRP単体を配布する](../development-order.md#u18-4)** · [実装する順番](../element-phases/18.md#unit-18-4)　[追加MOD向けの対応版表示](runtime.md#e-91cd25d0c6)、[既存世界への導入確認](runtime.md#e-4cb816489c)、[初回に見える遊びと対応モード](experience.md#e-c315e6983c)
