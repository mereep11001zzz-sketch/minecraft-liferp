# 住民の感情・身体・家庭・学校の制作要素

[制作要素の目次へ](README.md) · [発注順と依存関係](../development-order.md)

[住民の知識・会話](#g-c9b6f99fb4) · [人生開始・人物選択](#g-66d2767f2d) · [住まい・家事](#g-75bded3894) · [学校・学び](#g-0868f0c1e7) · [温度と日常生活](#g-5b169dab28) · [感情・性格・関係](#g-1120bb3d75) · [生活欲求・身体状態](#g-69c66b3381) · [食事の品質](#g-7919da566d)

<a id="g-c9b6f99fb4"></a>
## 住民の知識・会話

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-7c99202cb2"></a>**目撃の記憶** | 閉鎖を目撃した住民だけに、見た場所・時刻が残る。会話をつないだら二人に同じ質問をする。 | [03.1](../development-order.md#u03-1) ／ [03.2](../development-order.md#u03-2)・[14.3](../development-order.md#u14-3)・[16.4](../development-order.md#u16-4) |
| <a id="e-63b10e3713"></a>**伝聞の出所** | 人づてに聞いた情報に、誰からいつ聞いたかが残るか調べる。 | [03.1](../development-order.md#u03-1) ／ [03.6](../development-order.md#u03-6)・[14.3](../development-order.md#u14-3) |
| <a id="e-ee56d33364"></a>**質問の話題** | 同じ相手に場所と出来事をそれぞれ尋ね、答えか聞き返しを比べる。 | [03.2](../development-order.md#u03-2) ／ [03.3](../development-order.md#u03-3)・[07.2](../development-order.md#u07-2) |
| <a id="e-48951de6bd"></a>**話者の字幕** | 人が並んだ場面で、発話者と字幕の対応を目線と一緒に確かめる。 | [03.2](../development-order.md#u03-2) ／ [03.3](../development-order.md#u03-3) |
| <a id="e-e97fc1567e"></a>**音声入力の訂正** | 聞き違えた文字を直し、手で同じ文を打った場合と返答を比べる。 | [03.3](../development-order.md#u03-3) |
| <a id="e-37ace8d0a8"></a>**行動の代案** | 行き先が塞がった同じ場面で、情報・資源・気分が異なる二人の選択を見る。 | [03.4](../development-order.md#u03-4) ／ [05.2](../development-order.md#u05-2)・[06.3](../development-order.md#u06-3) |
| <a id="e-b2c15b8daf"></a>**経験の反映** | 一度失敗した住民に同じ状況を経験させ、次に選ぶ手段を確認する。 | [03.4](../development-order.md#u03-4) ／ [07.3](../development-order.md#u07-3) |
| <a id="e-f8b5b736b8"></a>**約束** | 依頼を受けた場合と断った場合で、翌日の予定と相手の認識を比べる。 | [03.5](../development-order.md#u03-5) ／ [04.7](../development-order.md#u04-7)・[14.2](../development-order.md#u14-2) |
| <a id="e-f79baed82f"></a>**地域の呼び名** | 知らない名を看板と住民から学び、別の住民に読みと意味を伝える。 | [03.6](../development-order.md#u03-6) |
| <a id="e-4b8a716d45"></a>**欲求** | いつもの品が買えない場面で、空腹など本人の欲求を一つ変えて選ぶ代案を比べる。 | [03.4](../development-order.md#u03-4) ／ [04.2](../development-order.md#u04-2)・[05.2](../development-order.md#u05-2) |
| <a id="e-7c87d5ed72"></a>**気分** | 同じ用事と所持金で気分だけを変え、頼む・待つなどの選択理由を読む。 | [03.4](../development-order.md#u03-4) ／ [03.5](../development-order.md#u03-5) |
| <a id="e-5cb27c6463"></a>**価値観** | 同じ二つの選択肢を知る住民で、本人が何を重く見るかと選択結果を対応させる。 | [03.4](../development-order.md#u03-4) ／ [03.5](../development-order.md#u03-5)・[07.5](../development-order.md#u07-5) |
| <a id="e-7fa917379a"></a>**人物同士の関係** | 依頼を受ける、断る場合を比べ、約束の有無と次に頼れる相手を分けて確認する。 | [03.5](../development-order.md#u03-5) ／ [04.7](../development-order.md#u04-7)・[16.1](../development-order.md#u16-1) |
| <a id="e-e5a72489b2"></a>**視覚と聴覚で分かる範囲** | 住民を扉の前と壁の裏に置き、消灯時も試す。戸を見た記憶と音だけを聞いた記憶で、後から答えられる内容を比べる。〔関連する既存設計 L-NPC-001・L-NPC-014・TR-NPC-01〕 | [03.1](../development-order.md#u03-1) ／ [03.2](../development-order.md#u03-2)・[06.2](../development-order.md#u06-2) |

<a id="g-66d2767f2d"></a>
## 人生開始・人物選択

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-9ca2ae3328"></a>**候補住民の背景** | 回答を替え、既存の小学生・高校生・大人の家族、出身、住まいを読み比べる。 | [04.3](../development-order.md#u04-3) ／ [04.4](../development-order.md#u04-4) |
| <a id="e-76c96d637a"></a>**開始時の人物割当** | 候補比較を取り消して選び直す。確定後に同じ住民IDで生活を引き継ぐ。 | [04.4](../development-order.md#u04-4) ／ [17.1](../development-order.md#u17-1)・[18.2](../development-order.md#u18-2) |

<a id="g-75bded3894"></a>
## 住まい・家事

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-e516996d59"></a>**生活時計** | 同じ時刻に保存し、稼働中の不在とサーバー停止後の予定を比べる。 | [04.1](../development-order.md#u04-1) ／ [07.1](../development-order.md#u07-1)・[18.1](../development-order.md#u18-1) |
| <a id="e-46fe45524e"></a>**寝床** | 就寝中の人物を横から見て、閉眼と身体を支える寝具の位置を確かめる。 | [04.1](../development-order.md#u04-1) ／ [12.6](../development-order.md#u12-6) |
| <a id="e-982a9bfe8c"></a>**家の収納** | 私物と家族共用の品を入れ、別居時に持ち出す物を照合する。 | [04.1](../development-order.md#u04-1) ／ [04.7](../development-order.md#u04-7)・[10.5](../development-order.md#u10-5) |
| <a id="e-161004c7b6"></a>**家庭の備蓄水** | 同じ家で一度水を使って残量を読み、後で地域から補給する。 | [04.1](../development-order.md#u04-1) ／ [04.6](../development-order.md#u04-6)・[15.1](../development-order.md#u15-1) |
| <a id="e-d269371438"></a>**鍋の加熱** | 一食分を加熱し、火を止めた時の鍋の温度と中身を確かめる。 | [04.5](../development-order.md#u04-5) ／ [04.2](../development-order.md#u04-2)・[12.7](../development-order.md#u12-7) |
| <a id="e-e5ad55ca86"></a>**一人分の取り分** | 二人に盛り、一皿を配膳した後の鍋と残り一皿の量を照合する。 | [04.5](../development-order.md#u04-5) ／ [04.2](../development-order.md#u04-2)・[12.7](../development-order.md#u12-7) |
| <a id="e-351a4e11c8"></a>**食卓の残り** | 家族が先に一人分を食べた後、残った皿と片付ける食器を数える。 | [04.2](../development-order.md#u04-2) ／ [12.7](../development-order.md#u12-7) |
| <a id="e-985bc9dbb3"></a>**洗濯中の上着** | ポケットを確かめて一着を洗い、乾燥途中に出入りして同じ服を追う。 | [04.6](../development-order.md#u04-6) ／ [18.1](../development-order.md#u18-1) |
| <a id="e-587b1f7aee"></a>**家事の分担** | 家族二人が引き受けた家事を見て、別居後の担当を照合する。 | [04.7](../development-order.md#u04-7) ／ [18.1](../development-order.md#u18-1) |
| <a id="e-911de8269c"></a>**世帯の合意** | 同居を受けた時と断った時で、鍵・共用品と住民の関係を比べる。 | [04.7](../development-order.md#u04-7) ／ [18.2](../development-order.md#u18-2) |

<a id="g-0868f0c1e7"></a>
## 学校・学び

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-9ea537dbc2"></a>**時間割** | 時限を変え、同じ家から出た生徒がどの授業に間に合うか確かめる。 | [07.1](../development-order.md#u07-1) ／ [13.7](../development-order.md#u13-7)・[17.2](../development-order.md#u17-2) |
| <a id="e-e43b5c147d"></a>**出欠** | 同じ授業で欠席・遅刻・出席を記録し、理解度と別々に読める。 | [07.2](../development-order.md#u07-2) ／ [07.3](../development-order.md#u07-3)・[07.5](../development-order.md#u07-5) |
| <a id="e-782e17d304"></a>**実習課題** | 一つの課題に回答し、提出済みの部分と次に取り組む部分を示す。 | [07.2](../development-order.md#u07-2) ／ [07.3](../development-order.md#u07-3)・[07.4](../development-order.md#u07-4) |
| <a id="e-b992f0435e"></a>**授業の委任** | 課題の途中で操作を任せ、戻ったときに同じ進捗から続ける。 | [07.3](../development-order.md#u07-3) ／ [18.1](../development-order.md#u18-1) |
| <a id="e-561129749a"></a>**教材** | 教師が回答に合わせて説明を替え、次の課題に理解が現れるか見る。 | [07.4](../development-order.md#u07-4) ／ [07.5](../development-order.md#u07-5) |
| <a id="e-631b1b49c8"></a>**進路希望** | 履修歴に応じて相談先を選び、委任していない選択は本人に残す。 | [07.5](../development-order.md#u07-5) ／ [18.1](../development-order.md#u18-1) |
| <a id="e-0f18225b47"></a>**補習日程** | 欠席した授業に別日を設定し、履修歴が追いつく過程を確認する。 | [07.5](../development-order.md#u07-5) |

<a id="g-5b169dab28"></a>
## 温度と日常生活

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-e6e2c8b597"></a>**住民の温冷感** | 同じ人が同じ外気で上着を替えたときの暑さ・寒さと、日陰・屋内・着替えの選択を比較する。〔関連する既存設計 LIFE-N035〕 | [04.1](../development-order.md#u04-1) ／ [03.4](../development-order.md#u03-4)・[09.1](../development-order.md#u09-1)・[15.2](../development-order.md#u15-2) |
| <a id="e-200ed22b69"></a>**衣服の保温と濡れ** | 同じ上着を乾いた時・濡れた時で着比べ、本人の温冷感、脱衣後の乾燥、同じ一着の所在を追う。〔関連する既存設計 LIFE-R-011・LIFE-N035〕 | [04.6](../development-order.md#u04-6) ／ [09.1](../development-order.md#u09-1)・[08.3](../development-order.md#u08-3) |
| <a id="e-86410bddd1"></a>**料理の提供温度** | 同じ鍋の二皿をすぐ配膳する場合と置いてから配膳する場合で比べ、皿の温度と各人の反応を記録する。〔関連する既存設計 04.5・LIFE-R-006〕 | [04.5](../development-order.md#u04-5) ／ [04.2](../development-order.md#u04-2)・[12.7](../development-order.md#u12-7) |

<a id="g-1120bb3d75"></a>
## 感情・性格・関係

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-05edd5825c"></a>**出来事への感情反応** | 誰がどの出来事をどう受け取ったかを記録し、直後の反応と時間がたった後の気分を別に比べる。〔追加設計案・参照 L-NPC-001・L-NPC-002〕 | [03.4](../development-order.md#u03-4) ／ [03.2](../development-order.md#u03-2)・[03.5](../development-order.md#u03-5) |
| <a id="e-4ce68d99a4"></a>**喜び・達成感** | 待っていた成果を知った本人の一言・表情を、気づいていない住民と比べる。〔追加設計案・参照 L-NPC-002・L-NPC-007〕 | [03.4](../development-order.md#u03-4) ／ [03.2](../development-order.md#u03-2)・[07.2](../development-order.md#u07-2) |
| <a id="e-0be0b2c74a"></a>**怒り・いらだち** | 約束を破られたと本人が知った時、経緯や価値観に応じて問い直す・距離を置くなどの反応が変わる。〔追加設計案・参照 03.4・03.5〕 | [03.4](../development-order.md#u03-4) ／ [03.2](../development-order.md#u03-2)・[03.5](../development-order.md#u03-5) |
| <a id="e-0fc0a9aaf1"></a>**悲しみ・落胆** | 望んだ進路がかなわないと知った人と、別の道を望んでいた人で、次に相談するか・休むかを比べる。〔追加設計案・参照 03.4・07.5〕 | [03.4](../development-order.md#u03-4) ／ [03.2](../development-order.md#u03-2)・[07.5](../development-order.md#u07-5) |
| <a id="e-eff4881a09"></a>**不安・安堵** | 本人が予兆を知った時、無事の知らせを受けた時、まだ届かない時の言葉や予定を見比べる。〔追加設計案・参照 03.1・03.4・PLAY-39〕 | [03.4](../development-order.md#u03-4) ／ [15.4](../development-order.md#u15-4)・[16.1](../development-order.md#u16-1) |
| <a id="e-4436fd9f3d"></a>**楽しさ** | 同じ余暇を過ごした二人の好みと満足の違いが、次の自由時間の候補に反映されるか見る。〔関連する既存設計 PLAY-39・PLAY-34・L-LIFE-006〕 | [04.1](../development-order.md#u04-1) ／ [13.7](../development-order.md#u13-7)・[14.2](../development-order.md#u14-2) |
| <a id="e-4b1477b812"></a>**性格による判断傾向** | 同じ知識・気分・資源で閉鎖に遭い、普段は自分で試す人と相談を好む人の選択を比較する。〔関連する既存設計 L-NPC-002・LIFE-N020〕 | [03.4](../development-order.md#u03-4) ／ [03.5](../development-order.md#u03-5)・[07.5](../development-order.md#u07-5) |
| <a id="e-65fc56ef73"></a>**相手への信頼** | 同じ頼みを、本人が約束を守る経験を重ねた相手と初対面の相手に出して比較する。〔追加設計案・参照 L-NPC-008・03.5〕 | [03.5](../development-order.md#u03-5) ／ [04.7](../development-order.md#u04-7)・[16.5](../development-order.md#u16-5) |
| <a id="e-dca0bfcc30"></a>**親しさ・愛着** | 一緒に過ごした経験を持つ本人が、別居後も相手を気遣うか、その人の側の記憶と予定で確かめる。〔追加設計案・参照 04.7・PLAY-41〕 | [04.7](../development-order.md#u04-7) ／ [03.5](../development-order.md#u03-5)・[18.2](../development-order.md#u18-2) |
| <a id="e-5e1eaf0286"></a>**個人の評判と噂** | 本人と初対面でも紹介を聞いた人と聞いていない人を比べ、出所と訂正が誰に届いたかを追う。〔関連する既存設計 L-NPC-008・PLAY-34〕 | [03.2](../development-order.md#u03-2) ／ [03.4](../development-order.md#u03-4)・[14.3](../development-order.md#u14-3) |
| <a id="e-4e586c6fbf"></a>**感情の見え方** | 同じ知らせへの返答を、言葉・視線・表情・身振りで合わせて見る。第三者には実際に見聞きした反応が届く。〔関連する既存設計 L-NPC-006・L-NPC-007・L-NPC-014〕 | [03.2](../development-order.md#u03-2) ／ [02.1](../development-order.md#u02-1)・[16.1](../development-order.md#u16-1) |

<a id="g-69c66b3381"></a>
## 生活欲求・身体状態

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-379e680e6d"></a>**空腹と満腹** | 同じ皿から実際に食べた量と本人の満腹の変化を照合し、料理を作っただけでは空腹が満たされないことを確かめる。〔関連する既存設計 PLAY-39・L-LIFE-005〕 | [04.2](../development-order.md#u04-2) ／ [03.4](../development-order.md#u03-4)・[05.2](../development-order.md#u05-2) |
| <a id="e-0e788b612f"></a>**喉の渇き** | 飲み水を受け取って飲んだ本人の変化と、コップや備蓄から減った水を一緒に確認する。〔追加設計案・参照 04.2・15.1〕 | [04.2](../development-order.md#u04-2) ／ [04.6](../development-order.md#u04-6)・[15.1](../development-order.md#u15-1) |
| <a id="e-12834f7cde"></a>**眠気と休息** | 仮眠・覚醒中の休息・通常睡眠を比べ、サーバー停止を挟んで再開しても休息時間が重ならないか確かめる。〔関連する既存設計 L-LIFE-008・r5:family/physical_condition〕 | [04.1](../development-order.md#u04-1) ／ [03.4](../development-order.md#u03-4)・[18.1](../development-order.md#u18-1) |
| <a id="e-5a0791e123"></a>**疲労と足運び** | 同じ体型・同じ道を休憩前後に歩き、足運びの違いと本人の疲労状態を照合する。〔関連する既存設計 02.1・r5:family/physical_condition〕 | [02.1](../development-order.md#u02-1) ／ [04.1](../development-order.md#u04-1)・[13.7](../development-order.md#u13-7) |
| <a id="e-299d7b4fc9"></a>**身体の清潔** | 入浴前後で本人の清潔状態と設備の使用を照合する。洗濯で変わるのは使った衣類の状態。〔関連する既存設計 PLAY-39・04.6〕 | [04.6](../development-order.md#u04-6) ／ [03.4](../development-order.md#u03-4)・[15.1](../development-order.md#u15-1) |
| <a id="e-ceed14025f"></a>**負傷後の動作と生活復帰** | 支援前後の同じ住民に立つ・歩く・帰る動作をさせ、必要な介助と本人の選択を確かめる。〔関連する既存設計 r5:family/physical_condition・U-04・U-05〕 | [16.1](../development-order.md#u16-1) ／ [02.1](../development-order.md#u02-1)・[16.5](../development-order.md#u16-5) |
| <a id="e-fb3a46392b"></a>**においと知覚** | においの発生場所、本人の距離、気づいた時刻を照合し、離れた住民が料理の存在を先に知ってしまわないか見る。〔関連する既存設計 L-NPC-014・PLAY-33〕 | [03.1](../development-order.md#u03-1) ／ [04.5](../development-order.md#u04-5)・[03.2](../development-order.md#u03-2) |

<a id="g-7919da566d"></a>
## 食事の品質

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-1eed6c1508"></a>**食材の鮮度** | 同じ収穫分を異なる時間・保管条件で保存し、料理に使った現物の履歴と仕上がりを比べる。〔追加設計案・参照 LIFE-N004・r5:family/food_recipe〕 | [04.5](../development-order.md#u04-5) ／ [09.2](../development-order.md#u09-2)・[12.7](../development-order.md#u12-7) |
| <a id="e-3d0e77e46a"></a>**料理の仕上がり** | 同じ材料と分量で調理の順番や加熱時間を一つ変え、二皿の出来と材料の残量を比べる。〔関連する既存設計 04.5・LIFE-R-006〕 | [04.5](../development-order.md#u04-5) ／ [04.2](../development-order.md#u04-2)・[12.7](../development-order.md#u12-7) |
| <a id="e-891b4faefe"></a>**味の好み** | 同じ鍋から二人に取り分け、料理自体の出来と食べた人それぞれの好み・反応を照合する。〔関連する既存設計 04.5・04.2・PLAY-34〕 | [04.2](../development-order.md#u04-2) ／ [03.4](../development-order.md#u03-4)・[12.7](../development-order.md#u12-7) |
