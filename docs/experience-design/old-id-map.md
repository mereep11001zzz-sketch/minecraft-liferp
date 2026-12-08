# 旧IDから新しい設計担当を引く

[設計フェーズ表](design-roadmap.md) ／ [実装フェーズ表](implementation-roadmap.md) ／ [フェーズ1の設計書](phase-01.md)

対象は[旧18フェーズ](roadmap-18.md)・[全要素台帳](inventory.md)・[親の直接前提](parent-deps.md)。既存334件とNEW 77件の計411要素、107親をそれぞれ一度ずつ掲載する。元IDを開くと比較原本・直接前提・失敗と復帰、D番号を開くと今回の設計の担当に戻れる。旧7段階の番号は当時の比較回を表す。親と子の担当が異なるときは、個々の定義には子の行、遊びをまとめて試す際には親の行を使う。誰が実行時の状態を書き換えるかは[共有する状態の担当](../ownership.md)を参照する。

近道　[旧18行](#old18) ／ [107親](#parents) ／ [自然](#cat-nature) ／ [身体と衣服](#cat-person) ／ [家庭・学校・住民](#cat-daily) ／ [素材・工房・建築](#cat-craft) ／ [街・公共](#cat-town) ／ [車と交通](#cat-vehicles) ／ [取引・事業](#cat-trade) ／ [競技・文化](#cat-culture) ／ [操作・表現](#cat-experience) ／ [導入・再開](#cat-runtime) ／ [NEW-R 操作・仕事](#cat-new-r) ／ [NEW-P 人物・活動](#cat-new-p) ／ [NEW-W 暮らし・移動](#cat-new-w) ／ [NEW-X 長期の遊び](#cat-new-x)

<a id="old18"></a>
## 旧18フェーズの読み替え

| 旧表の行 | 主な引渡し先 | 他の設計との境界 | 接続する設計 |
|---|---|---|---|
| 1　地形・地表・植生 | [D01](design-roadmap.md#d01) | 株の配置・支持高はD01。種固有の成立・更新はD03、石材の同定はD05、季節越しはD26。 | [D03](design-roadmap.md#d03)・[D05](design-roadmap.md#d05)・[D26](design-roadmap.md#d26) |
| 2　水辺と天候 | [D02](design-roadmap.md#d02) | 流れ・入水・上陸はD02。生息地を使う動物、取水設備、浸水後の復旧へ水位を渡す。 | [D04](design-roadmap.md#d04)・[D23](design-roadmap.md#d23) |
| 3　人物生成とキャラメイク | [D06](design-roadmap.md#d06) | 手動編集と自動生成は同じ部位版。開始背景はD10、着装はD07。 | [D07](design-roadmap.md#d07)・[D10](design-roadmap.md#d10) |
| 4　身体の動き・服・持ち物 | [D07](design-roadmap.md#d07) | 同じ体型で接触を再利用。切替時の入力復帰と知覚表示はD08、型紙の制作はD18。 | [D08](design-roadmap.md#d08)・[D18](design-roadmap.md#d18) |
| 5　街区・住居・施設の基本 | [D09](design-roadmap.md#d09) | 通れる間取り・入口と利用権はD09、施工はD18、地区内の配置はD25。 | [D18](design-roadmap.md#d18)・[D25](design-roadmap.md#d25) |
| 6　生活時間・家庭・日常 | [D10](design-roadmap.md#d10) | 開始・共有時計・世帯分担を担当。食材の保存・調理とNPCの判断は各担当へ。 | [D11](design-roadmap.md#d11)・[D16](design-roadmap.md#d16) |
| 7　NPCの生活・会話・関係 | [D11](design-roadmap.md#d11) | 連絡・約束・記憶の主体は当事者。通信の稼働状態と入力方式は別の引渡し。 | [D08](design-roadmap.md#d08)・[D23](design-roadmap.md#d23) |
| 8　学校・学び・技能 | [D12](design-roadmap.md#d12) | 授業の途中参加・委任・技能と、競技中のルールを分ける。 | [D13](design-roadmap.md#d13) |
| 9　スポーツ・遊び・文化 | [D13](design-roadmap.md#d13)・[D14](design-roadmap.md#d14) | 得点・試合・退場はD13、作品・貸出・公演・報道・公開遊具はD14。 | [D08](design-roadmap.md#d08) |
| 10　栽培・飼育・採取・料理 | [D15](design-roadmap.md#d15)・[D16](design-roadmap.md#d16) | 作業・預かり・収穫の配分はD15、食材になった後はD16。種・個体・鉱床の原状態は自然側で定義。 | [D03](design-roadmap.md#d03)・[D04](design-roadmap.md#d04)・[D05](design-roadmap.md#d05) |
| 11　家具・服・建物の設計と制作 | [D17](design-roadmap.md#d17)・[D18](design-roadmap.md#d18) | 生地・材・部材の加工と試作はD17、図面・仕立て・建込み・修理はD18。 | [D07](design-roadmap.md#d07)・[D09](design-roadmap.md#d09) |
| 12　車両・道路交通・整備 | [D19](design-roadmap.md#d19) | 運転・整備、乗降操作はD19。時刻表・運送引受・受渡しをD22へ。 | [D08](design-roadmap.md#d08)・[D22](design-roadmap.md#d22) |
| 13　仕事・事業・売買 | [D20](design-roadmap.md#d20)・[D21](design-roadmap.md#d21) | 賃金条件・権限・委任はD20。売場の在庫と金銭取引はD21で一度確定。 | [D17](design-roadmap.md#d17)・[D18](design-roadmap.md#d18) |
| 14　公共交通・物流・地域間移動 | [D22](design-roadmap.md#d22) | 席・積荷・受領者を引き継ぐ。運賃の記帳と車体の状態には既存の担当を使う。 | [D19](design-roadmap.md#d19)・[D21](design-roadmap.md#d21) |
| 15　公共サービス・社会の運営 | [D23](design-roadmap.md#d23)・[D24](design-roadmap.md#d24) | 設備の停止・復旧と、人の申請・担当交代・異議・生活復帰を分ける。 | [D09](design-roadmap.md#d09)・[D11](design-roadmap.md#d11) |
| 16　地域の成り立ちと長期変化 | [D25](design-roadmap.md#d25)・[D26](design-roadmap.md#d26) | 初期の地区差はD25、時間経過で変わる住所・資産・権利はD26。 | [D02](design-roadmap.md#d02)・[D03](design-roadmap.md#d03)・[D05](design-roadmap.md#d05) |
| 17　マルチプレイの規模と継続 | [D27](design-roadmap.md#d27) | 共有状態の永続化、切断・遠方・容量を担当。入力解除と更新配布から参照。 | [D08](design-roadmap.md#d08)・[D28](design-roadmap.md#d28) |
| 18　LifeRP単体での完成・配布 | [D28](design-roadmap.md#d28) | 単体導入・保護・版移行を担当。規模・再参加と各体験の実機記録を使う。 | [D27](design-roadmap.md#d27) |

## 旧IDが一つにまとまっていた範囲

旧09.1の「地質」「資源・鉱床の分布」はD05の出発点になる。石材・粘土・砂礫・鉱石ごとの種類・分布・発見・採掘・残量をD05で扱う。岩場の見た目と足場はD01が所有し、露頭の見え方が採れる資源と矛盾しないようD05へ支持面と表示位置を渡す。D17は採取後の現物・量・品質を受け取って加工する。

双岩沢で採用済みの草花Cは株・母群の配置、T076-121の根元Jは接地の比較原本。生育・受粉の原定義へは「作物の生育」「果樹の受粉」から戻る。D01は株の置き方・接地・歩行を、D03は種ごとの生育、結実・種子・栄養繁殖を担当する。D04は獣・鳥・魚・虫の生息・移動・採餌・成長・繁殖と個体差を担当する。訪花する虫の行動をD04が渡し、花の結実判定はD03だけが更新する。人が世話を引き受ける手順と収穫物の配分はD15に置く。各種・各鉱物の個別IDが従来台帳にすべて存在するわけではないため、上の分類の追記を歴史上の件数に加算しない。

郵便物の引受・不在時の保管・転送・受領（NEW-X07）はD22が担当し、住所の新旧をD26から受け取り、転送同意とその有効期限を照合する。同様に、応募した候補の割当はD10、外見の下書きと確定はD06が持つ。製品保証で対象を認定し回収を指揮するのはD20、現物の返品と返金の一回確定はD21が担う。

採取跡（旧親09.7）は採った人がどこで何を引き取ったかをD15で追う。再訪時の資源量を更新する担当は、株・切り株ならD03、魚の個体ならD04、鉱区ならD05。鉱石の枯渇に植物の再生規則を流用しない。

横断する操作は、たとえば試着・競技の当事者と結果をD07・D13が決め、モード終了後の入力・視点の返し方をD08が共通化する。共通の接触音（e-cd83b6e9db）はD08が、D07の接点・時刻・材質を受けて鳴らす。D27は再送後の重複防止と保存を担当する。店の試着予約はD21、学校の技能評価はD12でそれぞれの結果を使う。

<a id="parents"></a>
## 107親仕様の主な設計担当

親IDは当時の試験と直接前提を開く。旧発注番号、条件付きの枝、272の旧工程番号は[親・旧枝の対応表](legacy/parents.md)から引ける。技術照合[00](../bootstrap.md)は107親の外にある。[00-01](../element-phases/00.md#step-00-01)・[00-02](../element-phases/00.md#step-00-02)の元票も残し、前者の配布JARは[D28](design-roadmap.md#d28)、保存地点の目印は[D27](design-roadmap.md#d27)から再使用する。

| 親ID | 元の代表体験 | 旧段階 | 主担当 |
|---|---|---|---|
| [01.0](parent-deps.md#p-01-0) | 一人の自然な素体を実機で確かめる | [旧1](phase-index.md#stage-1) | [D06](design-roadmap.md#d06) |
| [01.1](parent-deps.md#p-01-1) | 一人・一着を実機で着替える | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [01.2](parent-deps.md#p-01-2) | 別体型にも同じ上着を着せる | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [01.3](parent-deps.md#p-01-3) | 顔と髪の設定を保存する | [旧2](phase-index.md#stage-2) | [D06](design-roadmap.md#d06) |
| [01.4](parent-deps.md#p-01-4) | 服の部位を編集して着回す | [旧3](phase-index.md#stage-3) | [D07](design-roadmap.md#d07) |
| [01.5](parent-deps.md#p-01-5) | 髪をほどき、結び直す | [旧3](phase-index.md#stage-3) | [D07](design-roadmap.md#d07) |
| [02.1](parent-deps.md#p-02-1) | 歩いて止まり、振り向く | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [02.2](parent-deps.md#p-02-2) | 品物を手に取り、収納する | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [02.3](parent-deps.md#p-02-3) | 椅子に座って立つ | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [02.4](parent-deps.md#p-02-4) | 道具を握って対象に使う | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [02.5](parent-deps.md#p-02-5) | 両手が塞がったまま頼まれる | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [02.6](parent-deps.md#p-02-6) | 物を取る動作を自分で組む | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [03.1](parent-deps.md#p-03-1) | 目撃した事実を記憶する | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [03.2](parent-deps.md#p-03-2) | 相手を選んで質問する | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [03.3](parent-deps.md#p-03-3) | 音声から同じ会話を使う | [旧3](phase-index.md#stage-3) | [D11](design-roadmap.md#d11) |
| [03.4](parent-deps.md#p-03-4) | 予定が崩れた後の行動を選ぶ | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [03.5](parent-deps.md#p-03-5) | 約束を結び、断り、予定を変える | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [03.6](parent-deps.md#p-03-6) | 現地の名前を調べる | [旧3](phase-index.md#stage-3) | [D11](design-roadmap.md#d11) |
| [04.1](parent-deps.md#p-04-1) | 一住戸で夜を過ごす | [旧2](phase-index.md#stage-2) | [D10](design-roadmap.md#d10) |
| [04.2](parent-deps.md#p-04-2) | 家族で食卓を使う | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [04.3](parent-deps.md#p-04-3) | 質問から候補住民を比べる | [旧2](phase-index.md#stage-2) | [D10](design-roadmap.md#d10) |
| [04.4](parent-deps.md#p-04-4) | 候補を選び、容姿を整えて始める | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [04.5](parent-deps.md#p-04-5) | 一食を料理して残りをしまう | [旧3](phase-index.md#stage-3) | [D16](design-roadmap.md#d16) |
| [04.6](parent-deps.md#p-04-6) | 使った水と衣類を片付ける | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [04.7](parent-deps.md#p-04-7) | 二人で暮らし始める | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [05.1](parent-deps.md#p-05-1) | 棚から選んで会計する | [旧3](phase-index.md#stage-3) | [D21](design-roadmap.md#d21) |
| [05.2](parent-deps.md#p-05-2) | 買えない理由から選び直す | [旧3](phase-index.md#stage-3) | [D21](design-roadmap.md#d21) |
| [05.3](parent-deps.md#p-05-3) | 購入履歴から返品する | [旧4](phase-index.md#stage-4) | [D21](design-roadmap.md#d21) |
| [05.4](parent-deps.md#p-05-4) | 同じ商品を店ごとに値付けする | [旧3](phase-index.md#stage-3) | [D21](design-roadmap.md#d21) |
| [05.5](parent-deps.md#p-05-5) | 試着と取り置きを使う | [旧3](phase-index.md#stage-3) | [D21](design-roadmap.md#d21) |
| [06.1](parent-deps.md#p-06-1) | 道路と横断地点を歩く | [旧2](phase-index.md#stage-2) | [D09](design-roadmap.md#d09) |
| [06.2](parent-deps.md#p-06-2) | 入口を開けて室内へ入る | [旧2](phase-index.md#stage-2) | [D09](design-roadmap.md#d09) |
| [06.3](parent-deps.md#p-06-3) | 通れないときの経路を選ぶ | [旧3](phase-index.md#stage-3) | [D09](design-roadmap.md#d09) |
| [06.4](parent-deps.md#p-06-4) | 往復中の街区を保存する | [旧4](phase-index.md#stage-4) | [D27](design-roadmap.md#d27) |
| [06.5](parent-deps.md#p-06-5) | 上階の店と裏の搬入口へ歩く | [旧4](phase-index.md#stage-4) | [D09](design-roadmap.md#d09) |
| [07.1](parent-deps.md#p-07-1) | 一日の時間割で登校する | [旧3](phase-index.md#stage-3) | [D12](design-roadmap.md#d12) |
| [07.2](parent-deps.md#p-07-2) | 一つの授業を手動で受ける | [旧3](phase-index.md#stage-3) | [D12](design-roadmap.md#d12) |
| [07.3](parent-deps.md#p-07-3) | 同じ授業を住民に任せる | [旧4](phase-index.md#stage-4) | [D12](design-roadmap.md#d12) |
| [07.4](parent-deps.md#p-07-4) | 教える側を遊ぶ | [旧4](phase-index.md#stage-4) | [D12](design-roadmap.md#d12) |
| [07.5](parent-deps.md#p-07-5) | 次の進路を選ぶ | [旧4](phase-index.md#stage-4) | [D12](design-roadmap.md#d12) |
| [08.1](parent-deps.md#p-08-1) | 一勤務を終えて賃金を受け取る | [旧3](phase-index.md#stage-3) | [D20](design-roadmap.md#d20) |
| [08.2](parent-deps.md#p-08-2) | 受注した部材を加工する | [旧3](phase-index.md#stage-3) | [D17](design-roadmap.md#d17) |
| [08.3](parent-deps.md#p-08-3) | 服飾デザイナーの受注品を納める | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [08.4](parent-deps.md#p-08-4) | 家具の設計を依頼主に渡す | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [08.5](parent-deps.md#p-08-5) | 建物の改装図を納める | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [08.6](parent-deps.md#p-08-6) | 試作品を比較し改良法を伝える | [旧4](phase-index.md#stage-4) | [D17](design-roadmap.md#d17) |
| [08.7](parent-deps.md#p-08-7) | 自作部材を図面に登録する | [旧2](phase-index.md#stage-2) | [D18](design-roadmap.md#d18) |
| [09.1](parent-deps.md#p-09-1) | 一つの流域の自然環境を歩く | [旧1](phase-index.md#stage-1) | [D01](design-roadmap.md#d01) |
| [09.2](parent-deps.md#p-09-2) | 一つの一次産品を収穫する | [旧3](phase-index.md#stage-3) | [D15](design-roadmap.md#d15) |
| [09.3](parent-deps.md#p-09-3) | 一種の野生動物を生息地で観察する | [旧3](phase-index.md#stage-3) | [D04](design-roadmap.md#d04) |
| [09.4](parent-deps.md#p-09-4) | 一頭の飼育を引き受ける | [旧3](phase-index.md#stage-3) | [D15](design-roadmap.md#d15) |
| [09.5](parent-deps.md#p-09-5) | ブリーダーが一組の親から子を育てる | [旧4](phase-index.md#stage-4) | [D15](design-roadmap.md#d15) |
| [09.6](parent-deps.md#p-09-6) | 果樹と花粉の移動を追う | [旧4](phase-index.md#stage-4) | [D03](design-roadmap.md#d03) |
| [09.7](parent-deps.md#p-09-7) | 採取した土地を再訪する | [旧4](phase-index.md#stage-4) | [D15](design-roadmap.md#d15) |
| [10.1](parent-deps.md#p-10-1) | 設計した家具を一脚製作・設置する | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [10.2](parent-deps.md#p-10-2) | 居室一室を施工する | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [10.3](parent-deps.md#p-10-3) | 営業中または入居中の一室を改装する | [旧5](phase-index.md#stage-5) | [D18](design-roadmap.md#d18) |
| [10.4](parent-deps.md#p-10-4) | 破損した一区画を修復する | [旧5](phase-index.md#stage-5) | [D18](design-roadmap.md#d18) |
| [10.5](parent-deps.md#p-10-5) | 部屋の賃貸契約を結ぶ | [旧4](phase-index.md#stage-4) | [D09](design-roadmap.md#d09) |
| [11.1](parent-deps.md#p-11-1) | 一台を運転・駐車する | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [11.2](parent-deps.md#p-11-2) | 積荷を工房へ配送する | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |
| [11.3](parent-deps.md#p-11-3) | 一台の部品を交換して試走する | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [11.4](parent-deps.md#p-11-4) | 車体の塗装を受注する | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [11.5](parent-deps.md#p-11-5) | 自転車で近所を往復する | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [11.6](parent-deps.md#p-11-6) | バスに乗り遅れて次を選ぶ | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |
| [11.7](parent-deps.md#p-11-7) | 駅で列車を乗り継ぐ | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |
| [11.8](parent-deps.md#p-11-8) | 港から船で荷を運ぶ | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |
| [11.9](parent-deps.md#p-11-9) | 航空便で旅行する | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |
| [11.10](parent-deps.md#p-11-10) | 車メーカーが別型式を生産する | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [12.1](parent-deps.md#p-12-1) | 店を一日営業する | [旧4](phase-index.md#stage-4) | [D20](design-roadmap.md#d20) |
| [12.2](parent-deps.md#p-12-2) | 欠品した一商品を発注する | [旧4](phase-index.md#stage-4) | [D21](design-roadmap.md#d21) |
| [12.3](parent-deps.md#p-12-3) | 従業員を雇い営業を任せる | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [12.4](parent-deps.md#p-12-4) | 銀行口座から一件支払う | [旧4](phase-index.md#stage-4) | [D21](design-roadmap.md#d21) |
| [12.5](parent-deps.md#p-12-5) | 収入を失った世帯が次の支払を組み直す | [旧5](phase-index.md#stage-5) | [D21](design-roadmap.md#d21) |
| [12.6](parent-deps.md#p-12-6) | 宿の一室を翌日の客に渡す | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [12.7](parent-deps.md#p-12-7) | 飲食店の一注文を閉じる | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [12.8](parent-deps.md#p-12-8) | 製品の不良ロットを回収する | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [12.9](parent-deps.md#p-12-9) | 同じブランドの型式と補修部品を売る | [旧5](phase-index.md#stage-5) | [D21](design-roadmap.md#d21) |
| [13.1](parent-deps.md#p-13-1) | 一種目の一試合 | [旧3](phase-index.md#stage-3) | [D13](design-roadmap.md#d13) |
| [13.2](parent-deps.md#p-13-2) | サッカーの一試合 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [13.3](parent-deps.md#p-13-3) | バスケットボールの一試合 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [13.4](parent-deps.md#p-13-4) | 野球の一試合 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [13.5](parent-deps.md#p-13-5) | テニスの一試合 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [13.6](parent-deps.md#p-13-6) | 対人・騎乗の競技 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [13.7](parent-deps.md#p-13-7) | 日常の運動と大会 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [14.1](parent-deps.md#p-14-1) | 一つの作品の制作と貸出 | [旧3](phase-index.md#stage-3) | [D14](design-roadmap.md#d14) |
| [14.2](parent-deps.md#p-14-2) | 一つの公演 | [旧4](phase-index.md#stage-4) | [D14](design-roadmap.md#d14) |
| [14.3](parent-deps.md#p-14-3) | 一つの報道と訂正 | [旧4](phase-index.md#stage-4) | [D14](design-roadmap.md#d14) |
| [14.4](parent-deps.md#p-14-4) | 一つの動く遊具から公開 | [旧4](phase-index.md#stage-4) | [D14](design-roadmap.md#d14) |
| [15.1](parent-deps.md#p-15-1) | 一軒へ水を届ける | [旧4](phase-index.md#stage-4) | [D23](design-roadmap.md#d23) |
| [15.2](parent-deps.md#p-15-2) | 一回路を止めて直す | [旧4](phase-index.md#stage-4) | [D23](design-roadmap.md#d23) |
| [15.3](parent-deps.md#p-15-3) | 回収先まで片付ける | [旧4](phase-index.md#stage-4) | [D23](design-roadmap.md#d23) |
| [15.4](parent-deps.md#p-15-4) | 一街区を復旧する | [旧5](phase-index.md#stage-5) | [D23](design-roadmap.md#d23) |
| [15.5](parent-deps.md#p-15-5) | 通信が止まった街で伝言を届ける | [旧5](phase-index.md#stage-5) | [D23](design-roadmap.md#d23) |
| [16.1](parent-deps.md#p-16-1) | 一件の支援と復帰 | [旧3](phase-index.md#stage-3) | [D24](design-roadmap.md#d24) |
| [16.2](parent-deps.md#p-16-2) | 一件の行政サービス | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |
| [16.3](parent-deps.md#p-16-3) | 一組織で役割を担う | [旧4](phase-index.md#stage-4) | [D24](design-roadmap.md#d24) |
| [16.4](parent-deps.md#p-16-4) | 一事件の通報と終結 | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |
| [16.5](parent-deps.md#p-16-5) | 一人の介助を別の担当者に渡す | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |
| [17.1](parent-deps.md#p-17-1) | 生活圏を一つ生成 | [旧6](phase-index.md#stage-6) | [D25](design-roadmap.md#d25) |
| [17.2](parent-deps.md#p-17-2) | 異なる二地区を比べる | [旧6](phase-index.md#stage-6) | [D25](design-roadmap.md#d25) |
| [17.3](parent-deps.md#p-17-3) | 街並みの世代を残す | [旧6](phase-index.md#stage-6) | [D26](design-roadmap.md#d26) |
| [17.4](parent-deps.md#p-17-4) | 産業の変化を暮らしへ返す | [旧6](phase-index.md#stage-6) | [D26](design-roadmap.md#d26) |
| [18.1](parent-deps.md#p-18-1) | 稼働中の不在と停止後の復帰 | [旧6](phase-index.md#stage-6) | [D27](design-roadmap.md#d27) |
| [18.2](parent-deps.md#p-18-2) | 引退・別居・世代を越えた継続 | [旧6](phase-index.md#stage-6) | [D26](design-roadmap.md#d26) |
| [18.3](parent-deps.md#p-18-3) | 長期・多数・複数人で再現 | [旧6](phase-index.md#stage-6) | [D27](design-roadmap.md#d27) |
| [18.4](parent-deps.md#p-18-4) | LifeRP単体を配布する | [旧7](phase-index.md#stage-7) | [D28](design-roadmap.md#d28) |

<a id="cat-nature"></a>
## 自然（32要素）

| 元ID・原本 | 元の要素・比較対象 | 旧段階 | 主担当 |
|---|---|---|---|
| [e-3d1e816c4f](legacy/nature.md#e-3d1e816c4f) | 流域 | [旧1](phase-index.md#stage-1) | [D01](design-roadmap.md#d01) |
| [e-b902247830](legacy/nature.md#e-b902247830) | 地質 | [旧2](phase-index.md#stage-2) | [D05](design-roadmap.md#d05) |
| [e-856853eb6a](legacy/nature.md#e-856853eb6a) | 作物の生育 | [旧3](phase-index.md#stage-3) | [D03](design-roadmap.md#d03) |
| [e-0c35e60c30](legacy/nature.md#e-0c35e60c30) | 採取跡 | [旧4](phase-index.md#stage-4) | [D15](design-roadmap.md#d15) |
| [e-c147afc51b](legacy/nature.md#e-c147afc51b) | 動物の骨格 | [旧3](phase-index.md#stage-3) | [D04](design-roadmap.md#d04) |
| [e-b674bdf45b](legacy/nature.md#e-b674bdf45b) | 生息場所 | [旧3](phase-index.md#stage-3) | [D04](design-roadmap.md#d04) |
| [e-bded2f78df](legacy/nature.md#e-bded2f78df) | 飼育当番 | [旧3](phase-index.md#stage-3) | [D15](design-roadmap.md#d15) |
| [e-17e8ea30ba](legacy/nature.md#e-17e8ea30ba) | 鼻の長さ | [旧4](phase-index.md#stage-4) | [D04](design-roadmap.md#d04) |
| [e-6681bf0ffd](legacy/nature.md#e-6681bf0ffd) | 毛量 | [旧4](phase-index.md#stage-4) | [D04](design-roadmap.md#d04) |
| [e-cf94826857](legacy/nature.md#e-cf94826857) | 繁殖系統 | [旧4](phase-index.md#stage-4) | [D04](design-roadmap.md#d04) |
| [e-10951399c3](legacy/nature.md#e-10951399c3) | 果樹の受粉 | [旧4](phase-index.md#stage-4) | [D03](design-roadmap.md#d03) |
| [e-5a502058d0](legacy/nature.md#e-5a502058d0) | 標高と高低差 | [旧1](phase-index.md#stage-1) | [D01](design-roadmap.md#d01) |
| [e-21f58988cf](legacy/nature.md#e-21f58988cf) | 斜面の傾斜 | [旧1](phase-index.md#stage-1) | [D01](design-roadmap.md#d01) |
| [e-275ec75601](legacy/nature.md#e-275ec75601) | 地形の起伏と谷筋 | [旧1](phase-index.md#stage-1) | [D01](design-roadmap.md#d01) |
| [e-bb0b6fcd3a](legacy/nature.md#e-bb0b6fcd3a) | 河川の水位 | [旧2](phase-index.md#stage-2) | [D02](design-roadmap.md#d02) |
| [e-e493d31225](legacy/nature.md#e-e493d31225) | 海岸の潮位 | [旧5](phase-index.md#stage-5) | [D02](design-roadmap.md#d02) |
| [e-975e6faa7f](legacy/nature.md#e-975e6faa7f) | 地下水位 | [旧4](phase-index.md#stage-4) | [D02](design-roadmap.md#d02) |
| [e-f91bd47089](legacy/nature.md#e-f91bd47089) | 土壌の保水と根域 | [旧3](phase-index.md#stage-3) | [D03](design-roadmap.md#d03) |
| [e-7f50d497e5](legacy/nature.md#e-7f50d497e5) | 湿地と岸辺 | [旧3](phase-index.md#stage-3) | [D02](design-roadmap.md#d02) |
| [e-76cb58804e](legacy/nature.md#e-76cb58804e) | 資源・鉱床の分布 | [旧3](phase-index.md#stage-3) | [D05](design-roadmap.md#d05) |
| [e-8ce623e119](legacy/nature.md#e-8ce623e119) | 地域の気候 | [旧2](phase-index.md#stage-2) | [D02](design-roadmap.md#d02) |
| [e-1efa3da639](legacy/nature.md#e-1efa3da639) | 季節と生物季節 | [旧3](phase-index.md#stage-3) | [D26](design-roadmap.md#d26) |
| [e-95a6109d1d](legacy/nature.md#e-95a6109d1d) | 天候の観測と予報 | [旧3](phase-index.md#stage-3) | [D02](design-roadmap.md#d02) |
| [e-216d0985b5](legacy/nature.md#e-216d0985b5) | 降雨と雨よけ | [旧2](phase-index.md#stage-2) | [D02](design-roadmap.md#d02) |
| [e-02c5e99301](legacy/nature.md#e-02c5e99301) | 降雪と積雪 | [旧4](phase-index.md#stage-4) | [D02](design-roadmap.md#d02) |
| [e-96e89d7748](legacy/nature.md#e-96e89d7748) | 外気温 | [旧2](phase-index.md#stage-2) | [D02](design-roadmap.md#d02) |
| [e-366d06c833](legacy/nature.md#e-366d06c833) | 風向・風の強さ | [旧2](phase-index.md#stage-2) | [D02](design-roadmap.md#d02) |
| [e-f530f46a3c](legacy/nature.md#e-f530f46a3c) | 空気の湿度 | [旧3](phase-index.md#stage-3) | [D02](design-roadmap.md#d02) |
| [e-3c5ecf67dc](legacy/nature.md#e-3c5ecf67dc) | 日照と日陰 | [旧2](phase-index.md#stage-2) | [D02](design-roadmap.md#d02) |
| [e-c04cfcc461](legacy/nature.md#e-c04cfcc461) | 微気候 | [旧3](phase-index.md#stage-3) | [D02](design-roadmap.md#d02) |
| [e-fb8b277984](legacy/nature.md#e-fb8b277984) | 凍結と融解 | [旧4](phase-index.md#stage-4) | [D02](design-roadmap.md#d02) |
| [e-95fc09273e](legacy/nature.md#e-95fc09273e) | 蒸発 | [旧3](phase-index.md#stage-3) | [D02](design-roadmap.md#d02) |

<a id="cat-person"></a>
## 身体と衣服（44要素）

| 元ID・原本 | 元の要素・比較対象 | 旧段階 | 主担当 |
|---|---|---|---|
| [e-1a3cd6e990](legacy/person.md#e-1a3cd6e990) | 素体の輪郭 | [旧1](phase-index.md#stage-1) | [D06](design-roadmap.md#d06) |
| [e-623291b641](legacy/person.md#e-623291b641) | 肩の回転支点 | [旧1](phase-index.md#stage-1) | [D06](design-roadmap.md#d06) |
| [e-ce867f1660](legacy/person.md#e-ce867f1660) | 肘の回転支点 | [旧1](phase-index.md#stage-1) | [D06](design-roadmap.md#d06) |
| [e-bc982aed8f](legacy/person.md#e-bc982aed8f) | 胸郭と背中の厚み | [旧1](phase-index.md#stage-1) | [D06](design-roadmap.md#d06) |
| [e-e24d0b92b2](legacy/person.md#e-e24d0b92b2) | 腰と骨盤の輪郭 | [旧1](phase-index.md#stage-1) | [D06](design-roadmap.md#d06) |
| [e-bf49083987](legacy/person.md#e-bf49083987) | 股関節と膝の位置 | [旧1](phase-index.md#stage-1) | [D06](design-roadmap.md#d06) |
| [e-b30913fc40](legacy/person.md#e-b30913fc40) | 肩幅 | [旧2](phase-index.md#stage-2) | [D06](design-roadmap.md#d06) |
| [e-26fde382b4](legacy/person.md#e-26fde382b4) | 腕の長さ | [旧2](phase-index.md#stage-2) | [D06](design-roadmap.md#d06) |
| [e-4be0f2ca90](legacy/person.md#e-4be0f2ca90) | 胴回り | [旧2](phase-index.md#stage-2) | [D06](design-roadmap.md#d06) |
| [e-45a21def46](legacy/person.md#e-45a21def46) | 顔の輪郭 | [旧2](phase-index.md#stage-2) | [D06](design-roadmap.md#d06) |
| [e-53e68fbd8e](legacy/person.md#e-53e68fbd8e) | 肌色 | [旧2](phase-index.md#stage-2) | [D06](design-roadmap.md#d06) |
| [e-abaca88402](legacy/person.md#e-abaca88402) | まぶたの形 | [旧2](phase-index.md#stage-2) | [D06](design-roadmap.md#d06) |
| [e-83936ee0eb](legacy/person.md#e-83936ee0eb) | 前髪 | [旧2](phase-index.md#stage-2) | [D06](design-roadmap.md#d06) |
| [e-1d9b249e59](legacy/person.md#e-1d9b249e59) | 後ろ髪 | [旧2](phase-index.md#stage-2) | [D06](design-roadmap.md#d06) |
| [e-3e5d576694](legacy/person.md#e-3e5d576694) | 髪の結び位置 | [旧3](phase-index.md#stage-3) | [D07](design-roadmap.md#d07) |
| [e-35b86ad1c6](legacy/person.md#e-35b86ad1c6) | 基礎服 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-82139ef0fe](legacy/person.md#e-82139ef0fe) | 上着の袖 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-01b82eeca2](legacy/person.md#e-01b82eeca2) | 袖口 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-156bcfbd4c](legacy/person.md#e-156bcfbd4c) | 襟 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-3230fb68c3](legacy/person.md#e-3230fb68c3) | 身頃 | [旧3](phase-index.md#stage-3) | [D07](design-roadmap.md#d07) |
| [e-796c98ba5f](legacy/person.md#e-796c98ba5f) | フード | [旧3](phase-index.md#stage-3) | [D07](design-roadmap.md#d07) |
| [e-5a39ee44af](legacy/person.md#e-5a39ee44af) | 服の型紙 | [旧3](phase-index.md#stage-3) | [D18](design-roadmap.md#d18) |
| [e-e607dcac9f](legacy/person.md#e-e607dcac9f) | 生地のUV | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-d0b73f4e55](legacy/person.md#e-d0b73f4e55) | 生地の画素密度 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-7a88269530](legacy/person.md#e-7a88269530) | 重ね順 | [旧3](phase-index.md#stage-3) | [D07](design-roadmap.md#d07) |
| [e-85a2205492](legacy/person.md#e-85a2205492) | 着用スロット | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-077e4a9d68](legacy/person.md#e-077e4a9d68) | 試着プレビュー | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-5bfac3abeb](legacy/person.md#e-5bfac3abeb) | 衣服の個体ID | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-b144ea04d6](legacy/person.md#e-b144ea04d6) | 衣服の所有者 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-835a08b67c](legacy/person.md#e-835a08b67c) | 足裏の接地 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-fd1bfbe7d8](legacy/person.md#e-fd1bfbe7d8) | 歩幅 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-bb8d96e13e](legacy/person.md#e-bb8d96e13e) | 視線 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-3b4614b6e4](legacy/person.md#e-3b4614b6e4) | まばたき | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-d4681055d6](legacy/person.md#e-d4681055d6) | 呼吸 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-280a38babe](legacy/person.md#e-280a38babe) | 口の動き | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-ba6c465112](legacy/person.md#e-ba6c465112) | 把持位置 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-cd83b6e9db](legacy/person.md#e-cd83b6e9db) | 接触音 | [旧2](phase-index.md#stage-2) | [D08](design-roadmap.md#d08) |
| [e-190f14ac69](legacy/person.md#e-190f14ac69) | 腰と座面の接触 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-1693751c40](legacy/person.md#e-1693751c40) | 座席の占有 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-b272373db2](legacy/person.md#e-b272373db2) | 品物の所在 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-b9ddff1700](legacy/person.md#e-b9ddff1700) | 荷物の仮置き | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-6e88b0d4fc](legacy/person.md#e-6e88b0d4fc) | 取る動作の順番 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-567026f00c](legacy/person.md#e-567026f00c) | 手の届く範囲 | [旧2](phase-index.md#stage-2) | [D08](design-roadmap.md#d08) |
| [e-72de0779d9](legacy/person.md#e-72de0779d9) | 重力による落下と着地 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |

<a id="cat-daily"></a>
## 家庭・学校・住民（57要素）

| 元ID・原本 | 元の要素・比較対象 | 旧段階 | 主担当 |
|---|---|---|---|
| [e-7c99202cb2](legacy/daily.md#e-7c99202cb2) | 目撃の記憶 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-63b10e3713](legacy/daily.md#e-63b10e3713) | 伝聞の出所 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-ee56d33364](legacy/daily.md#e-ee56d33364) | 質問の話題 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-48951de6bd](legacy/daily.md#e-48951de6bd) | 話者の字幕 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-e97fc1567e](legacy/daily.md#e-e97fc1567e) | 音声入力の訂正 | [旧3](phase-index.md#stage-3) | [D11](design-roadmap.md#d11) |
| [e-37ace8d0a8](legacy/daily.md#e-37ace8d0a8) | 行動の代案 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-b2c15b8daf](legacy/daily.md#e-b2c15b8daf) | 経験の反映 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-f8b5b736b8](legacy/daily.md#e-f8b5b736b8) | 約束 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-f79baed82f](legacy/daily.md#e-f79baed82f) | 地域の呼び名 | [旧3](phase-index.md#stage-3) | [D11](design-roadmap.md#d11) |
| [e-4b8a716d45](legacy/daily.md#e-4b8a716d45) | 欲求 | [旧2](phase-index.md#stage-2) | [D10](design-roadmap.md#d10) |
| [e-7c87d5ed72](legacy/daily.md#e-7c87d5ed72) | 気分 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-5cb27c6463](legacy/daily.md#e-5cb27c6463) | 価値観 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-7fa917379a](legacy/daily.md#e-7fa917379a) | 人物同士の関係 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-e5a72489b2](legacy/daily.md#e-e5a72489b2) | 視覚と聴覚で分かる範囲 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-9ca2ae3328](legacy/daily.md#e-9ca2ae3328) | 候補住民の背景 | [旧2](phase-index.md#stage-2) | [D10](design-roadmap.md#d10) |
| [e-76c96d637a](legacy/daily.md#e-76c96d637a) | 開始時の人物割当 | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [e-e516996d59](legacy/daily.md#e-e516996d59) | 生活時計 | [旧2](phase-index.md#stage-2) | [D10](design-roadmap.md#d10) |
| [e-46fe45524e](legacy/daily.md#e-46fe45524e) | 寝床 | [旧2](phase-index.md#stage-2) | [D10](design-roadmap.md#d10) |
| [e-982a9bfe8c](legacy/daily.md#e-982a9bfe8c) | 家の収納 | [旧2](phase-index.md#stage-2) | [D10](design-roadmap.md#d10) |
| [e-161004c7b6](legacy/daily.md#e-161004c7b6) | 家庭の備蓄水 | [旧2](phase-index.md#stage-2) | [D10](design-roadmap.md#d10) |
| [e-d269371438](legacy/daily.md#e-d269371438) | 鍋の加熱 | [旧3](phase-index.md#stage-3) | [D16](design-roadmap.md#d16) |
| [e-e5ad55ca86](legacy/daily.md#e-e5ad55ca86) | 一人分の取り分 | [旧3](phase-index.md#stage-3) | [D16](design-roadmap.md#d16) |
| [e-351a4e11c8](legacy/daily.md#e-351a4e11c8) | 食卓の残り | [旧3](phase-index.md#stage-3) | [D16](design-roadmap.md#d16) |
| [e-985bc9dbb3](legacy/daily.md#e-985bc9dbb3) | 洗濯中の上着 | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [e-587b1f7aee](legacy/daily.md#e-587b1f7aee) | 家事の分担 | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [e-911de8269c](legacy/daily.md#e-911de8269c) | 世帯の合意 | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [e-9ea537dbc2](legacy/daily.md#e-9ea537dbc2) | 時間割 | [旧3](phase-index.md#stage-3) | [D12](design-roadmap.md#d12) |
| [e-e43b5c147d](legacy/daily.md#e-e43b5c147d) | 出欠 | [旧3](phase-index.md#stage-3) | [D12](design-roadmap.md#d12) |
| [e-782e17d304](legacy/daily.md#e-782e17d304) | 実習課題 | [旧3](phase-index.md#stage-3) | [D12](design-roadmap.md#d12) |
| [e-b992f0435e](legacy/daily.md#e-b992f0435e) | 授業の委任 | [旧4](phase-index.md#stage-4) | [D12](design-roadmap.md#d12) |
| [e-561129749a](legacy/daily.md#e-561129749a) | 教材 | [旧4](phase-index.md#stage-4) | [D12](design-roadmap.md#d12) |
| [e-631b1b49c8](legacy/daily.md#e-631b1b49c8) | 進路希望 | [旧4](phase-index.md#stage-4) | [D12](design-roadmap.md#d12) |
| [e-0f18225b47](legacy/daily.md#e-0f18225b47) | 補習日程 | [旧4](phase-index.md#stage-4) | [D12](design-roadmap.md#d12) |
| [e-e6e2c8b597](legacy/daily.md#e-e6e2c8b597) | 住民の温冷感 | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [e-200ed22b69](legacy/daily.md#e-200ed22b69) | 衣服の保温と濡れ | [旧3](phase-index.md#stage-3) | [D07](design-roadmap.md#d07) |
| [e-86410bddd1](legacy/daily.md#e-86410bddd1) | 料理の提供温度 | [旧3](phase-index.md#stage-3) | [D16](design-roadmap.md#d16) |
| [e-05edd5825c](legacy/daily.md#e-05edd5825c) | 出来事への感情反応 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-4ce68d99a4](legacy/daily.md#e-4ce68d99a4) | 喜び・達成感 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-0be0b2c74a](legacy/daily.md#e-0be0b2c74a) | 怒り・いらだち | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-0fc0a9aaf1](legacy/daily.md#e-0fc0a9aaf1) | 悲しみ・落胆 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-eff4881a09](legacy/daily.md#e-eff4881a09) | 不安・安堵 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-4436fd9f3d](legacy/daily.md#e-4436fd9f3d) | 楽しさ | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-4b1477b812](legacy/daily.md#e-4b1477b812) | 性格による判断傾向 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-65fc56ef73](legacy/daily.md#e-65fc56ef73) | 相手への信頼 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-dca0bfcc30](legacy/daily.md#e-dca0bfcc30) | 親しさ・愛着 | [旧3](phase-index.md#stage-3) | [D11](design-roadmap.md#d11) |
| [e-5e1eaf0286](legacy/daily.md#e-5e1eaf0286) | 個人の評判と噂 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-4e586c6fbf](legacy/daily.md#e-4e586c6fbf) | 感情の見え方 | [旧3](phase-index.md#stage-3) | [D11](design-roadmap.md#d11) |
| [e-379e680e6d](legacy/daily.md#e-379e680e6d) | 空腹と満腹 | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [e-0e788b612f](legacy/daily.md#e-0e788b612f) | 喉の渇き | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [e-12834f7cde](legacy/daily.md#e-12834f7cde) | 眠気と休息 | [旧2](phase-index.md#stage-2) | [D10](design-roadmap.md#d10) |
| [e-5a0791e123](legacy/daily.md#e-5a0791e123) | 疲労と足運び | [旧2](phase-index.md#stage-2) | [D10](design-roadmap.md#d10) |
| [e-299d7b4fc9](legacy/daily.md#e-299d7b4fc9) | 身体の清潔 | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [e-ceed14025f](legacy/daily.md#e-ceed14025f) | 負傷後の動作と生活復帰 | [旧3](phase-index.md#stage-3) | [D24](design-roadmap.md#d24) |
| [e-fb3a46392b](legacy/daily.md#e-fb3a46392b) | においと知覚 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [e-1eed6c1508](legacy/daily.md#e-1eed6c1508) | 食材の鮮度 | [旧3](phase-index.md#stage-3) | [D16](design-roadmap.md#d16) |
| [e-3d0e77e46a](legacy/daily.md#e-3d0e77e46a) | 料理の仕上がり | [旧3](phase-index.md#stage-3) | [D16](design-roadmap.md#d16) |
| [e-891b4faefe](legacy/daily.md#e-891b4faefe) | 味の好み | [旧3](phase-index.md#stage-3) | [D16](design-roadmap.md#d16) |

<a id="cat-craft"></a>
## 素材・工房・建築（50要素）

| 元ID・原本 | 元の要素・比較対象 | 旧段階 | 主担当 |
|---|---|---|---|
| [e-80046a44a2](legacy/craft.md#e-80046a44a2) | 勤務記録 | [旧3](phase-index.md#stage-3) | [D20](design-roadmap.md#d20) |
| [e-30c803eb18](legacy/craft.md#e-30c803eb18) | 素材の加工面 | [旧3](phase-index.md#stage-3) | [D17](design-roadmap.md#d17) |
| [e-d0fb7623a0](legacy/craft.md#e-d0fb7623a0) | 端材 | [旧3](phase-index.md#stage-3) | [D17](design-roadmap.md#d17) |
| [e-1146fcb28e](legacy/craft.md#e-1146fcb28e) | 製造ロット | [旧3](phase-index.md#stage-3) | [D17](design-roadmap.md#d17) |
| [e-ae4b7854a8](legacy/craft.md#e-ae4b7854a8) | 工房の取付面 | [旧2](phase-index.md#stage-2) | [D18](design-roadmap.md#d18) |
| [e-379bba5b5f](legacy/craft.md#e-379bba5b5f) | 部材表 | [旧2](phase-index.md#stage-2) | [D18](design-roadmap.md#d18) |
| [e-7f1e32fc6d](legacy/craft.md#e-7f1e32fc6d) | 木目の向き | [旧3](phase-index.md#stage-3) | [D17](design-roadmap.md#d17) |
| [e-52d30ecd89](legacy/craft.md#e-52d30ecd89) | 仕立ての注文票 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-b8fd6c39d4](legacy/craft.md#e-b8fd6c39d4) | 家具の見積 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-47f8d29c95](legacy/craft.md#e-47f8d29c95) | 改装の寸法図 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-34bda0b483](legacy/craft.md#e-34bda0b483) | 試作の比較記録 | [旧4](phase-index.md#stage-4) | [D17](design-roadmap.md#d17) |
| [e-fdc2b96e27](legacy/craft.md#e-fdc2b96e27) | 部材と完成品の質量 | [旧3](phase-index.md#stage-3) | [D17](design-roadmap.md#d17) |
| [e-6dc24c2e2e](legacy/craft.md#e-6dc24c2e2e) | 製品一個の製造原価 | [旧3](phase-index.md#stage-3) | [D20](design-roadmap.md#d20) |
| [e-0ed50bc84f](legacy/craft.md#e-0ed50bc84f) | 椅子の脚 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-ad192073fc](legacy/craft.md#e-ad192073fc) | 横桟 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-f467a5f6c2](legacy/craft.md#e-f467a5f6c2) | 座板 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-b336778b11](legacy/craft.md#e-b336778b11) | 背板 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-a98854425f](legacy/craft.md#e-a98854425f) | 張地 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-37f608001a](legacy/craft.md#e-37f608001a) | クッション | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-d743563d67](legacy/craft.md#e-d743563d67) | 座面高 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-e8828f65e8](legacy/craft.md#e-e8828f65e8) | 重心・支持と転倒 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-789ebecdb4](legacy/craft.md#e-789ebecdb4) | 基礎 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-6d19ac2077](legacy/craft.md#e-6d19ac2077) | 柱 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-b4ac3dd1b2](legacy/craft.md#e-b4ac3dd1b2) | 梁 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-a30d8f6da6](legacy/craft.md#e-a30d8f6da6) | 床 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-a0ffe71d67](legacy/craft.md#e-a0ffe71d67) | 壁の開口 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-4a1ed14db3](legacy/craft.md#e-4a1ed14db3) | 屋根 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-2853730c1c](legacy/craft.md#e-2853730c1c) | 窓 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-3f84dbc911](legacy/craft.md#e-3f84dbc911) | 階段の納まり | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-e6f8f71464](legacy/craft.md#e-e6f8f71464) | 居住中の通路 | [旧5](phase-index.md#stage-5) | [D18](design-roadmap.md#d18) |
| [e-daacd3bbe6](legacy/craft.md#e-daacd3bbe6) | 瓦礫片 | [旧5](phase-index.md#stage-5) | [D18](design-roadmap.md#d18) |
| [e-8ec441dd8a](legacy/craft.md#e-8ec441dd8a) | 賃貸の鍵 | [旧4](phase-index.md#stage-4) | [D09](design-roadmap.md#d09) |
| [e-8503dfb139](legacy/craft.md#e-8503dfb139) | 歩道の段差 | [旧2](phase-index.md#stage-2) | [D09](design-roadmap.md#d09) |
| [e-1701af4ec8](legacy/craft.md#e-1701af4ec8) | 横断の待ち時間 | [旧2](phase-index.md#stage-2) | [D09](design-roadmap.md#d09) |
| [e-731a446b73](legacy/craft.md#e-731a446b73) | 扉の蝶番 | [旧2](phase-index.md#stage-2) | [D09](design-roadmap.md#d09) |
| [e-37190637b7](legacy/craft.md#e-37190637b7) | 扉の可動域 | [旧2](phase-index.md#stage-2) | [D09](design-roadmap.md#d09) |
| [e-25a8c7b258](legacy/craft.md#e-25a8c7b258) | 通れない時の経路 | [旧3](phase-index.md#stage-3) | [D09](design-roadmap.md#d09) |
| [e-2cc93c2ccb](legacy/craft.md#e-2cc93c2ccb) | 横断待ちの再開位置 | [旧4](phase-index.md#stage-4) | [D09](design-roadmap.md#d09) |
| [e-44bae608ab](legacy/craft.md#e-44bae608ab) | 上階への通路 | [旧4](phase-index.md#stage-4) | [D09](design-roadmap.md#d09) |
| [e-90a4e13229](legacy/craft.md#e-90a4e13229) | 搬入口 | [旧4](phase-index.md#stage-4) | [D09](design-roadmap.md#d09) |
| [e-7d09a1a25e](legacy/craft.md#e-7d09a1a25e) | 加工中の素材温度 | [旧3](phase-index.md#stage-3) | [D17](design-roadmap.md#d17) |
| [e-70bd90b0d1](legacy/craft.md#e-70bd90b0d1) | 熱の受け渡し量 | [旧3](phase-index.md#stage-3) | [D17](design-roadmap.md#d17) |
| [e-d3fbb2d554](legacy/craft.md#e-d3fbb2d554) | 素材の組成 | [旧3](phase-index.md#stage-3) | [D17](design-roadmap.md#d17) |
| [e-398bc15ce8](legacy/craft.md#e-398bc15ce8) | 加工精度と寸法差 | [旧4](phase-index.md#stage-4) | [D17](design-roadmap.md#d17) |
| [e-050ae9cac4](legacy/craft.md#e-050ae9cac4) | 表面の仕上がり | [旧4](phase-index.md#stage-4) | [D17](design-roadmap.md#d17) |
| [e-e8f835464c](legacy/craft.md#e-e8f835464c) | 摩耗の進み | [旧3](phase-index.md#stage-3) | [D17](design-roadmap.md#d17) |
| [e-2794855434](legacy/craft.md#e-2794855434) | 破れと補修跡 | [旧3](phase-index.md#stage-3) | [D18](design-roadmap.md#d18) |
| [e-37eb8a3899](legacy/craft.md#e-37eb8a3899) | 部材の破損と残存性能 | [旧5](phase-index.md#stage-5) | [D18](design-roadmap.md#d18) |
| [e-dccd48d15a](legacy/craft.md#e-dccd48d15a) | 研究で得た知識の伝授 | [旧4](phase-index.md#stage-4) | [D17](design-roadmap.md#d17) |
| [e-54a87ddfcb](legacy/craft.md#e-54a87ddfcb) | 工程途中での職人の引き継ぎ | [旧3](phase-index.md#stage-3) | [D20](design-roadmap.md#d20) |

<a id="cat-town"></a>
## 街・公共（36要素）

| 元ID・原本 | 元の要素・比較対象 | 旧段階 | 主担当 |
|---|---|---|---|
| [e-0c2dee0d31](legacy/town.md#e-0c2dee0d31) | 取水地点 | [旧4](phase-index.md#stage-4) | [D23](design-roadmap.md#d23) |
| [e-18f9959bc3](legacy/town.md#e-18f9959bc3) | 給水の受け口 | [旧4](phase-index.md#stage-4) | [D23](design-roadmap.md#d23) |
| [e-a86876d35e](legacy/town.md#e-a86876d35e) | 電気の供給回路 | [旧4](phase-index.md#stage-4) | [D23](design-roadmap.md#d23) |
| [e-e02835ff0a](legacy/town.md#e-e02835ff0a) | 暖冷房・換気系統 | [旧4](phase-index.md#stage-4) | [D23](design-roadmap.md#d23) |
| [e-f8841e5531](legacy/town.md#e-f8841e5531) | 燃料の供給系統 | [旧4](phase-index.md#stage-4) | [D23](design-roadmap.md#d23) |
| [e-73b1d80233](legacy/town.md#e-73b1d80233) | 通信回線の稼働状態 | [旧4](phase-index.md#stage-4) | [D23](design-roadmap.md#d23) |
| [e-6623b96bd2](legacy/town.md#e-6623b96bd2) | 排水の回収先 | [旧4](phase-index.md#stage-4) | [D23](design-roadmap.md#d23) |
| [e-940733ecbc](legacy/town.md#e-940733ecbc) | 廃材の回収荷 | [旧4](phase-index.md#stage-4) | [D23](design-roadmap.md#d23) |
| [e-433104e17a](legacy/town.md#e-433104e17a) | 伝言の配達記録 | [旧5](phase-index.md#stage-5) | [D11](design-roadmap.md#d11) |
| [e-f9daf44d47](legacy/town.md#e-f9daf44d47) | 災害の予兆 | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |
| [e-eb49f7c3b4](legacy/town.md#e-eb49f7c3b4) | 代替供給先 | [旧5](phase-index.md#stage-5) | [D23](design-roadmap.md#d23) |
| [e-ab82d1ee52](legacy/town.md#e-ab82d1ee52) | 仮住居の割当 | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |
| [e-d74ed1058a](legacy/town.md#e-d74ed1058a) | 街区の復旧状況 | [旧5](phase-index.md#stage-5) | [D23](design-roadmap.md#d23) |
| [e-94f31a61cb](legacy/town.md#e-94f31a61cb) | 支援への同意 | [旧3](phase-index.md#stage-3) | [D24](design-roadmap.md#d24) |
| [e-5bada9deda](legacy/town.md#e-5bada9deda) | 介助担当の引継ぎ | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |
| [e-a239576237](legacy/town.md#e-a239576237) | 組織の役割 | [旧4](phase-index.md#stage-4) | [D24](design-roadmap.md#d24) |
| [e-6595c9a7be](legacy/town.md#e-6595c9a7be) | 工事の許可記録 | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |
| [e-1f14d2da62](legacy/town.md#e-1f14d2da62) | 公共予算の支出 | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |
| [e-be0aef3e15](legacy/town.md#e-be0aef3e15) | 事件の証言記録 | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |
| [e-9d1f264738](legacy/town.md#e-9d1f264738) | 預り品の返還 | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |
| [e-789ff27dc8](legacy/town.md#e-789ff27dc8) | 処分への異議 | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |
| [e-85e7dbc84c](legacy/town.md#e-85e7dbc84c) | 街の成立履歴 | [旧6](phase-index.md#stage-6) | [D25](design-roadmap.md#d25) |
| [e-57778d936b](legacy/town.md#e-57778d936b) | 施設の生成位置 | [旧6](phase-index.md#stage-6) | [D25](design-roadmap.md#d25) |
| [e-a820e78395](legacy/town.md#e-a820e78395) | 住居と世帯の割当 | [旧6](phase-index.md#stage-6) | [D25](design-roadmap.md#d25) |
| [e-56c2eb10d8](legacy/town.md#e-56c2eb10d8) | 地区別の通学・通勤経路 | [旧6](phase-index.md#stage-6) | [D25](design-roadmap.md#d25) |
| [e-7e907f1f0b](legacy/town.md#e-7e907f1f0b) | 代替施設への経路 | [旧6](phase-index.md#stage-6) | [D25](design-roadmap.md#d25) |
| [e-2cae91dd1c](legacy/town.md#e-2cae91dd1c) | 街並みの工法履歴 | [旧6](phase-index.md#stage-6) | [D26](design-roadmap.md#d26) |
| [e-4424e02db8](legacy/town.md#e-4424e02db8) | 産業変化後の空室 | [旧6](phase-index.md#stage-6) | [D26](design-roadmap.md#d26) |
| [e-ee2591b6bf](legacy/town.md#e-ee2591b6bf) | 産業変化後の客足 | [旧6](phase-index.md#stage-6) | [D26](design-roadmap.md#d26) |
| [e-a60ea296e2](legacy/town.md#e-a60ea296e2) | 室温と空調の届く範囲 | [旧4](phase-index.md#stage-4) | [D23](design-roadmap.md#d23) |
| [e-6ea7be17fc](legacy/town.md#e-6ea7be17fc) | 結露と漏水 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-596c6610fe](legacy/town.md#e-596c6610fe) | 壁・窓の断熱 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-2fab1764b7](legacy/town.md#e-2fab1764b7) | 冷蔵庫内の温度 | [旧4](phase-index.md#stage-4) | [D16](design-roadmap.md#d16) |
| [e-b3c23b3c7a](legacy/town.md#e-b3c23b3c7a) | 浸水域と引き水 | [旧5](phase-index.md#stage-5) | [D23](design-roadmap.md#d23) |
| [e-fd3293961b](legacy/town.md#e-fd3293961b) | 地盤の揺れと建物の支持 | [旧5](phase-index.md#stage-5) | [D18](design-roadmap.md#d18) |
| [e-c5354ad73e](legacy/town.md#e-c5354ad73e) | 局所火災と避難経路 | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |

<a id="cat-vehicles"></a>
## 車と交通（21要素）

| 元ID・原本 | 元の要素・比較対象 | 旧段階 | 主担当 |
|---|---|---|---|
| [e-bf969b171d](legacy/vehicles.md#e-bf969b171d) | 車台 | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [e-ddf38d633f](legacy/vehicles.md#e-ddf38d633f) | 車軸 | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [e-e72977aa01](legacy/vehicles.md#e-e72977aa01) | 前輪の操舵 | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [e-ddec97c4a3](legacy/vehicles.md#e-ddec97c4a3) | ホイール | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [e-3165b2f93b](legacy/vehicles.md#e-3165b2f93b) | フェンダー | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [e-6fc592c2be](legacy/vehicles.md#e-6fc592c2be) | 車体外板 | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [e-c5da5e9d46](legacy/vehicles.md#e-c5da5e9d46) | 車両座席 | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [e-ac65390c0d](legacy/vehicles.md#e-ac65390c0d) | 荷室 | [旧5](phase-index.md#stage-5) | [D19](design-roadmap.md#d19) |
| [e-147c688ca9](legacy/vehicles.md#e-147c688ca9) | 車の灯具 | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [e-0eaf89dd3c](legacy/vehicles.md#e-0eaf89dd3c) | 車体塗装 | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [e-07928b2c13](legacy/vehicles.md#e-07928b2c13) | デカール | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [e-fc210e4cd9](legacy/vehicles.md#e-fc210e4cd9) | 駆動の接続 | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [e-6eb2766a29](legacy/vehicles.md#e-6eb2766a29) | 路面の摩擦と制動距離 | [旧5](phase-index.md#stage-5) | [D19](design-roadmap.md#d19) |
| [e-481c58c6a7](legacy/vehicles.md#e-481c58c6a7) | 荷下ろし | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |
| [e-4e351d2234](legacy/vehicles.md#e-4e351d2234) | 自転車の駐輪 | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [e-b65f22a5fb](legacy/vehicles.md#e-b65f22a5fb) | 停留所 | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |
| [e-52184f8146](legacy/vehicles.md#e-52184f8146) | 列車の乗換 | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |
| [e-fb58cf1681](legacy/vehicles.md#e-fb58cf1681) | 船着場の係留点 | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |
| [e-83acda5ef0](legacy/vehicles.md#e-83acda5ef0) | 預け手荷物 | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |
| [e-b0108cea3c](legacy/vehicles.md#e-b0108cea3c) | 宿泊振替 | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |
| [e-42b5811b73](legacy/vehicles.md#e-42b5811b73) | 船の浮力と喫水 | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |

<a id="cat-trade"></a>
## 取引・事業（27要素）

| 元ID・原本 | 元の要素・比較対象 | 旧段階 | 主担当 |
|---|---|---|---|
| [e-3f30711dc3](legacy/trade.md#e-3f30711dc3) | 売場の在庫 | [旧3](phase-index.md#stage-3) | [D21](design-roadmap.md#d21) |
| [e-11abb2b42f](legacy/trade.md#e-11abb2b42f) | 会計の取引記録 | [旧3](phase-index.md#stage-3) | [D21](design-roadmap.md#d21) |
| [e-b63d16af30](legacy/trade.md#e-b63d16af30) | 買えない理由の表示 | [旧3](phase-index.md#stage-3) | [D21](design-roadmap.md#d21) |
| [e-b814c1ff73](legacy/trade.md#e-b814c1ff73) | 返品の検品 | [旧4](phase-index.md#stage-4) | [D21](design-roadmap.md#d21) |
| [e-e67c87436b](legacy/trade.md#e-e67c87436b) | 店別の値札 | [旧3](phase-index.md#stage-3) | [D21](design-roadmap.md#d21) |
| [e-d0b4ff8d45](legacy/trade.md#e-d0b4ff8d45) | 売場の試着枠 | [旧3](phase-index.md#stage-3) | [D21](design-roadmap.md#d21) |
| [e-6f1436f134](legacy/trade.md#e-6f1436f134) | 取り置き期限 | [旧3](phase-index.md#stage-3) | [D21](design-roadmap.md#d21) |
| [e-9993e0f267](legacy/trade.md#e-9993e0f267) | 営業日程 | [旧4](phase-index.md#stage-4) | [D20](design-roadmap.md#d20) |
| [e-6a476b8df4](legacy/trade.md#e-6a476b8df4) | 仕入伝票 | [旧4](phase-index.md#stage-4) | [D21](design-roadmap.md#d21) |
| [e-7ad04d7312](legacy/trade.md#e-7ad04d7312) | 従業員の権限 | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [e-e87115c6f7](legacy/trade.md#e-e87115c6f7) | 支店間の移送 | [旧5](phase-index.md#stage-5) | [D21](design-roadmap.md#d21) |
| [e-446e04ffbe](legacy/trade.md#e-446e04ffbe) | 家計口座と法人口座 | [旧4](phase-index.md#stage-4) | [D21](design-roadmap.md#d21) |
| [e-69cd97abd3](legacy/trade.md#e-69cd97abd3) | 返済期日 | [旧5](phase-index.md#stage-5) | [D21](design-roadmap.md#d21) |
| [e-5fe372b5d7](legacy/trade.md#e-5fe372b5d7) | 客室割当 | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [e-38d46423d6](legacy/trade.md#e-38d46423d6) | 飲食店の注文票 | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [e-50b7dbd9d1](legacy/trade.md#e-50b7dbd9d1) | 回収対象リスト | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [e-6264c9f604](legacy/trade.md#e-6264c9f604) | 需給と補充の遅れ | [旧4](phase-index.md#stage-4) | [D21](design-roadmap.md#d21) |
| [e-82a11b9ef0](legacy/trade.md#e-82a11b9ef0) | ブランドの共通意匠 | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [e-a496469296](legacy/trade.md#e-a496469296) | 車種の型式 | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [e-782ae66183](legacy/trade.md#e-782ae66183) | 部品の適合規格 | [旧2](phase-index.md#stage-2) | [D18](design-roadmap.md#d18) |
| [e-1ded3683d4](legacy/trade.md#e-1ded3683d4) | 補修部品の部番 | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [e-491bf457cc](legacy/trade.md#e-491bf457cc) | 製品の年式 | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [e-57279820f7](legacy/trade.md#e-57279820f7) | 店頭での品質比較 | [旧3](phase-index.md#stage-3) | [D21](design-roadmap.md#d21) |
| [e-bf73d594e9](legacy/trade.md#e-bf73d594e9) | 製造不良と保証 | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [e-223c2a71bd](legacy/trade.md#e-223c2a71bd) | 接客・提供の品質 | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [e-063694c107](legacy/trade.md#e-063694c107) | 客室の清掃状態 | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [e-88e8281f20](legacy/trade.md#e-88e8281f20) | ブランドの評判 | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |

<a id="cat-culture"></a>
## 競技・文化（23要素）

| 元ID・原本 | 元の要素・比較対象 | 旧段階 | 主担当 |
|---|---|---|---|
| [e-d8d0dc6042](legacy/culture.md#e-d8d0dc6042) | ラリーの打点 | [旧3](phase-index.md#stage-3) | [D13](design-roadmap.md#d13) |
| [e-9d43fb6ff1](legacy/culture.md#e-9d43fb6ff1) | サッカーのゴール面 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [e-58e4fd8daa](legacy/culture.md#e-58e4fd8daa) | ピッチの境界線 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [e-cf17d02f1a](legacy/culture.md#e-cf17d02f1a) | バスケットのリング | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [e-d0f3fff024](legacy/culture.md#e-d0f3fff024) | 野球の塁 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [e-43750020e2](legacy/culture.md#e-43750020e2) | テニスの着地点 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [e-ed0dc0dcd4](legacy/culture.md#e-ed0dc0dcd4) | 競技用の装具 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [e-097ac15763](legacy/culture.md#e-097ac15763) | 得点表示 | [旧3](phase-index.md#stage-3) | [D13](design-roadmap.md#d13) |
| [e-b08b6b35d0](legacy/culture.md#e-b08b6b35d0) | サーブ権とローテーション | [旧3](phase-index.md#stage-3) | [D13](design-roadmap.md#d13) |
| [e-9f742fe8e6](legacy/culture.md#e-9f742fe8e6) | ドリブル中の保持状態 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [e-7e7f74a3fe](legacy/culture.md#e-7e7f74a3fe) | 野球の攻守交代 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [e-dc1b3b03a2](legacy/culture.md#e-dc1b3b03a2) | テニスのサービス順 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [e-d8f5d5d286](legacy/culture.md#e-d8f5d5d286) | 競技の参加・中止意思 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [e-b00c1ccffd](legacy/culture.md#e-b00c1ccffd) | 大会の規則設定 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [e-4e84a64b77](legacy/culture.md#e-4e84a64b77) | 大会の参加枠 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [e-107f97cf97](legacy/culture.md#e-107f97cf97) | 作品の版 | [旧3](phase-index.md#stage-3) | [D14](design-roadmap.md#d14) |
| [e-23f946262a](legacy/culture.md#e-23f946262a) | 作品の貸出記録 | [旧3](phase-index.md#stage-3) | [D14](design-roadmap.md#d14) |
| [e-bc0f06ad3a](legacy/culture.md#e-bc0f06ad3a) | 公演の会場割当 | [旧4](phase-index.md#stage-4) | [D14](design-roadmap.md#d14) |
| [e-ab1f903667](legacy/culture.md#e-ab1f903667) | 公演の録音・撮影 | [旧4](phase-index.md#stage-4) | [D14](design-roadmap.md#d14) |
| [e-de2a506275](legacy/culture.md#e-de2a506275) | 記事の訂正版 | [旧4](phase-index.md#stage-4) | [D14](design-roadmap.md#d14) |
| [e-3b5882d646](legacy/culture.md#e-3b5882d646) | 遊具の作動条件 | [旧4](phase-index.md#stage-4) | [D14](design-roadmap.md#d14) |
| [e-79b80edc03](legacy/culture.md#e-79b80edc03) | 公開遊具の利用権 | [旧4](phase-index.md#stage-4) | [D14](design-roadmap.md#d14) |
| [e-921200d3ff](legacy/culture.md#e-921200d3ff) | 評判と流行の伝わり方 | [旧4](phase-index.md#stage-4) | [D14](design-roadmap.md#d14) |

<a id="cat-experience"></a>
## 操作・表現（23要素）

| 元ID・原本 | 元の要素・比較対象 | 旧段階 | 主担当 |
|---|---|---|---|
| [e-34194fabea](legacy/experience.md#e-34194fabea) | 今日やりたいことの発見 | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [e-9dbda017ce](legacy/experience.md#e-9dbda017ce) | 行動の選択と結果の違い | [旧3](phase-index.md#stage-3) | [D08](design-roadmap.md#d08) |
| [e-5db2f8d59f](legacy/experience.md#e-5db2f8d59f) | 遊びの手応えと再挑戦 | [旧4](phase-index.md#stage-4) | [D08](design-roadmap.md#d08) |
| [e-6d10c5feea](legacy/experience.md#e-6d10c5feea) | 日常動作のテンポ | [旧2](phase-index.md#stage-2) | [D08](design-roadmap.md#d08) |
| [e-d197a862c9](legacy/experience.md#e-d197a862c9) | 待つ間の過ごし方 | [旧2](phase-index.md#stage-2) | [D10](design-roadmap.md#d10) |
| [e-e838e8c8c2](legacy/experience.md#e-e838e8c8c2) | 失敗理由と再試行の入口 | [旧3](phase-index.md#stage-3) | [D08](design-roadmap.md#d08) |
| [e-7d06a2c539](legacy/experience.md#e-7d06a2c539) | 役割を選び直す自由 | [旧3](phase-index.md#stage-3) | [D20](design-roadmap.md#d20) |
| [e-62ec0ab86e](legacy/experience.md#e-62ec0ab86e) | 入力の腕前と人物の技能 | [旧3](phase-index.md#stage-3) | [D12](design-roadmap.md#d12) |
| [e-e0c306d68b](legacy/experience.md#e-e0c306d68b) | 手動と委任の公平さ | [旧4](phase-index.md#stage-4) | [D12](design-roadmap.md#d12) |
| [e-4199e51433](legacy/experience.md#e-4199e51433) | プレイヤー不在の街への再参加 | [旧6](phase-index.md#stage-6) | [D27](design-roadmap.md#d27) |
| [e-005f93fd22](legacy/experience.md#e-005f93fd22) | 文字と音声で同じ会話を選ぶ | [旧3](phase-index.md#stage-3) | [D11](design-roadmap.md#d11) |
| [e-31e18d0aa5](legacy/experience.md#e-31e18d0aa5) | 無音でも分かる行動の結果 | [旧2](phase-index.md#stage-2) | [D08](design-roadmap.md#d08) |
| [e-a3597bdbf2](legacy/experience.md#e-a3597bdbf2) | 操作の割り当て変更 | [旧2](phase-index.md#stage-2) | [D08](design-roadmap.md#d08) |
| [e-35fe3be1fc](legacy/experience.md#e-35fe3be1fc) | 手元を隠さない操作表示 | [旧2](phase-index.md#stage-2) | [D08](design-roadmap.md#d08) |
| [e-8f5cc61628](legacy/experience.md#e-8f5cc61628) | 標識と文字の視認性 | [旧2](phase-index.md#stage-2) | [D08](design-roadmap.md#d08) |
| [e-c315e6983c](legacy/experience.md#e-c315e6983c) | 初回に見える遊びと対応モード | [旧3](phase-index.md#stage-3) | [D28](design-roadmap.md#d28) |
| [e-9e732bb80a](legacy/experience.md#e-9e732bb80a) | シルエットと用途の読みやすさ | [旧1](phase-index.md#stage-1) | [D08](design-roadmap.md#d08) |
| [e-872caa564e](legacy/experience.md#e-872caa564e) | 造形の比率と部品数 | [旧1](phase-index.md#stage-1) | [D08](design-roadmap.md#d08) |
| [e-b83e326ff6](legacy/experience.md#e-b83e326ff6) | 色の段階と陰影の統一 | [旧1](phase-index.md#stage-1) | [D08](design-roadmap.md#d08) |
| [e-4253d102ba](legacy/experience.md#e-4253d102ba) | 動作と接触音の同期 | [旧2](phase-index.md#stage-2) | [D08](design-roadmap.md#d08) |
| [e-92ba0d13c9](legacy/experience.md#e-92ba0d13c9) | 音の方向・距離・遮蔽 | [旧4](phase-index.md#stage-4) | [D08](design-roadmap.md#d08) |
| [e-98c1d91b8f](legacy/experience.md#e-98c1d91b8f) | 材質と荷重で変わる足音 | [旧2](phase-index.md#stage-2) | [D08](design-roadmap.md#d08) |
| [e-b3b957dedf](legacy/experience.md#e-b3b957dedf) | 取り消せる編集操作 | [旧2](phase-index.md#stage-2) | [D08](design-roadmap.md#d08) |

<a id="cat-runtime"></a>
## 導入・再開（21要素）

| 元ID・原本 | 元の要素・比較対象 | 旧段階 | 主担当 |
|---|---|---|---|
| [e-8868ef1715](legacy/runtime.md#e-8868ef1715) | LifeRPの配布JAR | [旧1](phase-index.md#stage-1) | [D28](design-roadmap.md#d28) |
| [e-f8149a9bf5](legacy/runtime.md#e-f8149a9bf5) | 保存地点の目印 | [旧1](phase-index.md#stage-1) | [D27](design-roadmap.md#d27) |
| [e-86c7e332fd](legacy/runtime.md#e-86c7e332fd) | 試着画面の入力復帰 | [旧2](phase-index.md#stage-2) | [D08](design-roadmap.md#d08) |
| [e-3ff413e258](legacy/runtime.md#e-3ff413e258) | 既存テクスチャの素材参照 | [旧1](phase-index.md#stage-1) | [D07](design-roadmap.md#d07) |
| [e-72f0efa580](legacy/runtime.md#e-72f0efa580) | 壁材の反復模様 | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [e-4655d11738](legacy/runtime.md#e-4655d11738) | LOW設定での衣服の輪郭 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [e-f00d662c20](legacy/runtime.md#e-f00d662c20) | 不在中の活動報告 | [旧5](phase-index.md#stage-5) | [D27](design-roadmap.md#d27) |
| [e-de06aad7a3](legacy/runtime.md#e-de06aad7a3) | 停止時刻からの再開 | [旧2](phase-index.md#stage-2) | [D27](design-roadmap.md#d27) |
| [e-09e7da5f88](legacy/runtime.md#e-09e7da5f88) | 引退による操作権の引渡し | [旧6](phase-index.md#stage-6) | [D26](design-roadmap.md#d26) |
| [e-8e5de6cfb8](legacy/runtime.md#e-8e5de6cfb8) | 世代を越す権利 | [旧6](phase-index.md#stage-6) | [D26](design-roadmap.md#d26) |
| [e-d3abf84c57](legacy/runtime.md#e-d3abf84c57) | 遠方の更新頻度 | [旧5](phase-index.md#stage-5) | [D27](design-roadmap.md#d27) |
| [e-47e2c8cea9](legacy/runtime.md#e-47e2c8cea9) | セーブの版移行 | [旧6](phase-index.md#stage-6) | [D28](design-roadmap.md#d28) |
| [e-91cd25d0c6](legacy/runtime.md#e-91cd25d0c6) | 追加MOD向けの対応版表示 | [旧7](phase-index.md#stage-7) | [D28](design-roadmap.md#d28) |
| [e-4cb816489c](legacy/runtime.md#e-4cb816489c) | 既存世界への導入確認 | [旧7](phase-index.md#stage-7) | [D28](design-roadmap.md#d28) |
| [e-aa172a1b57](legacy/runtime.md#e-aa172a1b57) | 同時操作の競合解決 | [旧2](phase-index.md#stage-2) | [D27](design-roadmap.md#d27) |
| [e-6ef10408f1](legacy/runtime.md#e-6ef10408f1) | 応答喪失後の再送 | [旧3](phase-index.md#stage-3) | [D27](design-roadmap.md#d27) |
| [e-1fb5242ea8](legacy/runtime.md#e-1fb5242ea8) | 中断した作業の再開点 | [旧3](phase-index.md#stage-3) | [D27](design-roadmap.md#d27) |
| [e-06d02d3467](legacy/runtime.md#e-06d02d3467) | フレーム時間と画面の引っ掛かり | [旧1](phase-index.md#stage-1) | [D27](design-roadmap.md#d27) |
| [e-1cec3e173b](legacy/runtime.md#e-1cec3e173b) | サーバー更新時間と入力の遅れ | [旧2](phase-index.md#stage-2) | [D27](design-roadmap.md#d27) |
| [e-21ee78588e](legacy/runtime.md#e-21ee78588e) | 長時間利用時のメモリ | [旧6](phase-index.md#stage-6) | [D27](design-roadmap.md#d27) |
| [e-e445ff2c87](legacy/runtime.md#e-e445ff2c87) | 負荷上限に達した時の受付 | [旧5](phase-index.md#stage-5) | [D27](design-roadmap.md#d27) |

<a id="cat-new-r"></a>
## NEW-R 操作・仕事（21要素）

| 元ID・原本 | 元の要素・比較対象 | 旧段階 | 主担当 |
|---|---|---|---|
| [NEW-R01](new-elements.md#new-r01) | 押したまま近くの対象が替わる | [旧2](phase-index.md#stage-2) | [D08](design-roadmap.md#d08) |
| [NEW-R02](new-elements.md#new-r02) | 操作途中で別モードに入って戻る | [旧2](phase-index.md#stage-2) | [D08](design-roadmap.md#d08) |
| [NEW-R03](new-elements.md#new-r03) | 手の予備動作を見てから相手が品を動かす | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [NEW-R04](new-elements.md#new-r04) | 委任先の支出上限・有効期限を決める | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [NEW-R05](new-elements.md#new-r05) | 判断待ちの仕事を翌日一件だけ引き取る | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [NEW-R06](new-elements.md#new-r06) | 単発の見習いから専門工程を受ける | [旧4](phase-index.md#stage-4) | [D20](design-roadmap.md#d20) |
| [NEW-R07](new-elements.md#new-r07) | 仲間と創業し、退職時に契約を引き継ぐ | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [NEW-R08](new-elements.md#new-r08) | 注文の一部だけ検収し、残りを手直しする | [旧4](phase-index.md#stage-4) | [D20](design-roadmap.md#d20) |
| [NEW-R09](new-elements.md#new-r09) | 途中退職・欠勤時の賃金を照合する | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [NEW-R10](new-elements.md#new-r10) | 転売後の不良品を現所有者が窓口に持ち込む | [旧5](phase-index.md#stage-5) | [D20](design-roadmap.md#d20) |
| [NEW-R11](new-elements.md#new-r11) | 貸出品や落とし物を特徴から受け取る | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |
| [NEW-R12](new-elements.md#new-r12) | 支援を取り消し、別担当と普通の生活へ戻る | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |
| [NEW-R13](new-elements.md#new-r13) | 行政の決裁と工事の利用開始を照らす | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |
| [NEW-R14](new-elements.md#new-r14) | 事件の訂正・異議で権限と生活を戻す | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |
| [NEW-R15](new-elements.md#new-r15) | 休み方を変えた二人の一日を比較する | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [NEW-R16](new-elements.md#new-r16) | 地図を閉じて看板と自分の状態だけで目的地に着く | [旧3](phase-index.md#stage-3) | [D08](design-roadmap.md#d08) |
| [NEW-R17](new-elements.md#new-r17) | 待ち列を離れて戻り、呼ばれた順を知る | [旧3](phase-index.md#stage-3) | [D08](design-roadmap.md#d08) |
| [NEW-R18](new-elements.md#new-r18) | 新規参加のロードが終わった瞬間に動く | [旧1](phase-index.md#stage-1) | [D08](design-roadmap.md#d08) |
| [NEW-R19](new-elements.md#new-r19) | 集中・分散・同時通話で同じ約束を守る | [旧6](phase-index.md#stage-6) | [D27](design-roadmap.md#d27) |
| [NEW-R20](new-elements.md#new-r20) | 旧記録に存在しない情報を更新後に見分ける | [旧6](phase-index.md#stage-6) | [D28](design-roadmap.md#d28) |
| [NEW-R21](new-elements.md#new-r21) | 閉店・引退時に未納品と作品の権利を承継する | [旧6](phase-index.md#stage-6) | [D26](design-roadmap.md#d26) |

<a id="cat-new-p"></a>
## NEW-P 人物・活動（25要素）

| 元ID・原本 | 元の要素・比較対象 | 旧段階 | 主担当 |
|---|---|---|---|
| [NEW-P01](new-elements.md#new-p01) | 開始時の世帯資源へのアクセス | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [NEW-P02](new-elements.md#new-p02) | 候補の仮押さえと外見下書きの持ち帰り | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [NEW-P03](new-elements.md#new-p03) | 横髪・分け目・装具の取付空間 | [旧3](phase-index.md#stage-3) | [D06](design-roadmap.md#d06) |
| [NEW-P04](new-elements.md#new-p04) | 年代・体格・服・接触位置の適合範囲 | [旧3](phase-index.md#stage-3) | [D07](design-roadmap.md#d07) |
| [NEW-P05](new-elements.md#new-p05) | 生成住民と手動編集の共通部位版 | [旧3](phase-index.md#stage-3) | [D06](design-roadmap.md#d06) |
| [NEW-P06](new-elements.md#new-p06) | 髪・裾の追従と姿勢の優先順位 | [旧2](phase-index.md#stage-2) | [D07](design-roadmap.md#d07) |
| [NEW-P07](new-elements.md#new-p07) | 媒体をまたぐ同じ話題・参加者 | [旧3](phase-index.md#stage-3) | [D11](design-roadmap.md#d11) |
| [NEW-P08](new-elements.md#new-p08) | 伝言の到達と読了・返信権 | [旧3](phase-index.md#stage-3) | [D11](design-roadmap.md#d11) |
| [NEW-P09](new-elements.md#new-p09) | 遠方通話の継続・保留・不在着信 | [旧3](phase-index.md#stage-3) | [D11](design-roadmap.md#d11) |
| [NEW-P10](new-elements.md#new-p10) | 集合変更と参加者別の承諾 | [旧3](phase-index.md#stage-3) | [D11](design-roadmap.md#d11) |
| [NEW-P11](new-elements.md#new-p11) | 意味確認と未知入力の会話試験 | [旧3](phase-index.md#stage-3) | [D11](design-roadmap.md#d11) |
| [NEW-P12](new-elements.md#new-p12) | 失敗した選択を再評価する条件 | [旧2](phase-index.md#stage-2) | [D11](design-roadmap.md#d11) |
| [NEW-P13](new-elements.md#new-p13) | 遅刻者が途中から授業に入る入口 | [旧3](phase-index.md#stage-3) | [D12](design-roadmap.md#d12) |
| [NEW-P14](new-elements.md#new-p14) | 授業の手動と自動で同一人物を占有 | [旧4](phase-index.md#stage-4) | [D12](design-roadmap.md#d12) |
| [NEW-P15](new-elements.md#new-p15) | 教員交代と返却待ちの課題 | [旧4](phase-index.md#stage-4) | [D12](design-roadmap.md#d12) |
| [NEW-P16](new-elements.md#new-p16) | 下校時の迎え・待ち合わせの引き渡し | [旧3](phase-index.md#stage-3) | [D12](design-roadmap.md#d12) |
| [NEW-P17](new-elements.md#new-p17) | 部活用具の返却と次の利用枠 | [旧4](phase-index.md#stage-4) | [D12](design-roadmap.md#d12) |
| [NEW-P18](new-elements.md#new-p18) | 試合終了から通常操作へ移る境界 | [旧3](phase-index.md#stage-3) | [D13](design-roadmap.md#d13) |
| [NEW-P19](new-elements.md#new-p19) | 競技中の交代と一球の継承 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [NEW-P20](new-elements.md#new-p20) | 同意した架空対戦とアクセシブルな中止入力 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [NEW-P21](new-elements.md#new-p21) | 試合時計と観客の途中入場 | [旧4](phase-index.md#stage-4) | [D13](design-roadmap.md#d13) |
| [NEW-P22](new-elements.md#new-p22) | 共同制作の同じ箇所を直した時の下書き | [旧4](phase-index.md#stage-4) | [D14](design-roadmap.md#d14) |
| [NEW-P23](new-elements.md#new-p23) | 公演記録の公開範囲と撤収引継ぎ | [旧4](phase-index.md#stage-4) | [D14](design-roadmap.md#d14) |
| [NEW-P24](new-elements.md#new-p24) | 訂正を読んだ人だけが覚え直す | [旧4](phase-index.md#stage-4) | [D11](design-roadmap.md#d11) |
| [NEW-P25](new-elements.md#new-p25) | 公開遊具の停止後に退場して再開 | [旧4](phase-index.md#stage-4) | [D14](design-roadmap.md#d14) |

<a id="cat-new-w"></a>
## NEW-W 暮らし・移動（21要素）

| 元ID・原本 | 元の要素・比較対象 | 旧段階 | 主担当 |
|---|---|---|---|
| [NEW-W01](new-elements.md#new-w01) | 家族に夕食の代替材料を任せる | [旧3](phase-index.md#stage-3) | [D10](design-roadmap.md#d10) |
| [NEW-W02](new-elements.md#new-w02) | 停電中に弁当を別の冷蔵庫へ移す | [旧5](phase-index.md#stage-5) | [D16](design-roadmap.md#d16) |
| [NEW-W03](new-elements.md#new-w03) | 工具を持ったまま車に乗る | [旧4](phase-index.md#stage-4) | [D19](design-roadmap.md#d19) |
| [NEW-W04](new-elements.md#new-w04) | 荷を積んだ車が地区の境を越える | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |
| [NEW-W05](new-elements.md#new-w05) | 受取人のいない店へ荷を配送する | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |
| [NEW-W06](new-elements.md#new-w06) | 欠航時、先に着いた本人が遅れた手荷物を受け取る | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |
| [NEW-W07](new-elements.md#new-w07) | 同じ木材を壁用にまとめ、補修や指定寸法の材を取り分ける | [旧4](phase-index.md#stage-4) | [D17](design-roadmap.md#d17) |
| [NEW-W08](new-elements.md#new-w08) | 一本の長い棚板を選び、端材を別の棚に使う | [旧4](phase-index.md#stage-4) | [D17](design-roadmap.md#d17) |
| [NEW-W09](new-elements.md#new-w09) | 住人と台車で改装前に実物大の部屋を試す | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [NEW-W10](new-elements.md#new-w10) | 二人が一室の異なる箇所と同じ梁を同時に編集する | [旧4](phase-index.md#stage-4) | [D18](design-roadmap.md#d18) |
| [NEW-W11](new-elements.md#new-w11) | 留守の間に工事を進め、住みながら鍵と荷物を使う | [旧5](phase-index.md#stage-5) | [D18](design-roadmap.md#d18) |
| [NEW-W12](new-elements.md#new-w12) | 給水車から容器へ必要分だけ取り、共同水場から持ち帰る | [旧4](phase-index.md#stage-4) | [D23](design-roadmap.md#d23) |
| [NEW-W13](new-elements.md#new-w13) | 雨で遅れた家族の迎えを別の人に頼む | [旧4](phase-index.md#stage-4) | [D10](design-roadmap.md#d10) |
| [NEW-W14](new-elements.md#new-w14) | 収穫日に売る分・種用・家で食べる分を分ける | [旧3](phase-index.md#stage-3) | [D15](design-roadmap.md#d15) |
| [NEW-W15](new-elements.md#new-w15) | 囲いから離れた飼育動物を預かり先で見つけて返す | [旧4](phase-index.md#stage-4) | [D15](design-roadmap.md#d15) |
| [NEW-W16](new-elements.md#new-w16) | 家庭ごみ・工事廃材の回収を依頼し、混入物だけ持ち戻る | [旧5](phase-index.md#stage-5) | [D23](design-roadmap.md#d23) |
| [NEW-W17](new-elements.md#new-w17) | 道路が開いても家族・預かり品・動物の復帰を別々に確かめる | [旧5](phase-index.md#stage-5) | [D24](design-roadmap.md#d24) |
| [NEW-W18](new-elements.md#new-w18) | 同じ気候の二地区で通学・通院・配送先を探す | [旧6](phase-index.md#stage-6) | [D25](design-roadmap.md#d25) |
| [NEW-W19](new-elements.md#new-w19) | 雨漏りを拭き、修理後に同じ雨で再発を確かめる | [旧5](phase-index.md#stage-5) | [D18](design-roadmap.md#d18) |
| [NEW-W20](new-elements.md#new-w20) | 複数人が同じ乗降口で台車を押し、席と通路を譲る | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |
| [NEW-W21](new-elements.md#new-w21) | 修復後に借りた部品を返し、使える瓦礫を資材として回す | [旧5](phase-index.md#stage-5) | [D18](design-roadmap.md#d18) |

<a id="cat-new-x"></a>
## NEW-X 長期の遊び（10要素）

| 元ID・原本 | 元の要素・比較対象 | 旧段階 | 主担当 |
|---|---|---|---|
| [NEW-X01](new-elements.md#new-x01) | 自分で音を鳴らし、友達・NPCと合奏する | [旧4](phase-index.md#stage-4) | [D14](design-roadmap.md#d14) |
| [NEW-X02](new-elements.md#new-x02) | 同じ版木の旧版と新版で作品を刷り、別の家に飾る | [旧4](phase-index.md#stage-4) | [D14](design-roadmap.md#d14) |
| [NEW-X03](new-elements.md#new-x03) | 自作の盤で手番・手札を持つ相手と遊ぶ | [旧4](phase-index.md#stage-4) | [D14](design-roadmap.md#d14) |
| [NEW-X04](new-elements.md#new-x04) | 発明した電子遊具を停電・過負荷から再開する | [旧4](phase-index.md#stage-4) | [D14](design-roadmap.md#d14) |
| [NEW-X05](new-elements.md#new-x05) | 前便が遅れた時に折返し便を走らせる | [旧5](phase-index.md#stage-5) | [D22](design-roadmap.md#d22) |
| [NEW-X06](new-elements.md#new-x06) | 充電や給油の途中で旅程を変える | [旧5](phase-index.md#stage-5) | [D19](design-roadmap.md#d19) |
| [NEW-X07](new-elements.md#new-x07) | 旧住所宛の郵便を転送し、封入した作品を本人が受け取る | [旧6](phase-index.md#stage-6) | [D22](design-roadmap.md#d22) |
| [NEW-X08](new-elements.md#new-x08) | 秋に落葉を集めた二地点を翌季に訪れる | [旧6](phase-index.md#stage-6) | [D26](design-roadmap.md#d26) |
| [NEW-X09](new-elements.md#new-x09) | 別の工房が自作の補修法を試してから量産へ移す | [旧5](phase-index.md#stage-5) | [D17](design-roadmap.md#d17) |
| [NEW-X10](new-elements.md#new-x10) | 引退して別の住民として入り、預かり品を元の持ち主へ戻す | [旧6](phase-index.md#stage-6) | [D26](design-roadmap.md#d26) |
