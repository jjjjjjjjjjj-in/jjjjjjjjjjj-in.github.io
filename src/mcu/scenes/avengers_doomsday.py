# 『アベンジャーズ／ドゥームズデイ』シーンごとの詳しいあらすじ
# 2026-12-21 公開（12/18）の直後に作成。英語版・日本語版ウィキペディア、MCU Wiki、GamesRadar+、The Sacred Timeline、
# The Movie Spoiler、Mary & Blake、VG+、ピクシーンなど、観た人の記録をつき合わせて順番と事実を確かめた。
# 資料どうしで食い違う所は書いていないか、「はっきり描かれない」と書いた：
#   最初に消える世界の番号（Earth-1127 が多数。Earth-96283 とする資料もある）、616の砲を水で壊す案を出した人、
#   砲がX-MENの世界へ向けられた細かい手順、生き残りが集まった場所（ウィキペディアと出来事のページに合わせて828のスティーブの家とした）、
#   プロフェッサーX・ミスティーク・ボブ・シャン・チー・マグニートー・ネイモアの生死。
# 日本語のせりふ（字幕・吹替）は確かめられなかったので、カギかっこで引用せず内容だけ書いた。
# 形: ("見出し", "本文", "Heading", "Text")。本文の \n は段落の区切り。文章はすべて自分の言葉で書いた。
SCENE_NUMBERS = True  # 場面に「部-番号」を付ける（観ながら照らし合わせるため）
SCENES = [
    ("第1部 ぶつかり合う世界", "Part 1: Worlds collide", [
        ("逃げ出す小さな宇宙船",
         "2つの地球がぶつかり、こわれていく。その直前に、1人乗りの小さな宇宙船が、助けを求める信号を出しながら宇宙へ逃げ出す。\n"
         "だれが乗っているのかは、まだ分からない。この船は映画のいちばん最後にもう一度出てくる。",
         "A small ship gets away",
         "Two Earths crash into each other. Just before they break apart, a tiny one-person craft escapes into space, sending out a distress signal.\n"
         "We don't see who is aboard. The ship returns at the very end of the film."),
        ("X-MENの世界に迫る、もう1つの地球",
         "マルチバース（たくさんの宇宙）が次々にこわれている。別々の宇宙の地球どうしが近づいてぶつかる現象は「インカージョン」と呼ばれる。\n"
         "X-MENの世界（Earth-10005）にも、別の地球（Earth-1127）が迫っていた。話し合いで解決しようとしたがうまくいかず、2つの世界は、相手を先に消そうとする戦いを続けている。",
         "Another Earth closes in on the X-Men",
         "The multiverse is falling apart. When Earths from different universes drift together and collide, it's called an incursion.\n"
         "Another world, Earth-1127, is closing in on the X-Men's Earth-10005. Attempts at a peaceful answer have failed, and the two worlds are at war, each trying to wipe out the other first."),
        ("爆弾を運ぶローガンとウェイド",
         "X-MENのリーダー、サイクロップスは、ローガン（ウルヴァリン）とウェイド（デッドプール）に、相手の地球を消す「反物質爆弾」をしかける仕事をたくす。\n"
         "2人を乗せたジェット機は相手の世界のニューヨークに落ちる。街を守る部隊がグライダーに乗っておそいかかり、ウェイドが戦っている間に、ローガンは爆弾を動かそうとする。",
         "Logan and Wade carry the bomb",
         "X-Men leader Cyclops sends Logan (Wolverine) and Wade (Deadpool) to plant an antimatter bomb that will erase the other Earth.\n"
         "Their jet goes down in that world's New York. Defenders on gliders attack, and while Wade holds them off, Logan tries to set the bomb."),
        ("スパイダーマンの願い",
         "ローガンの前に現れたのは、この世界を守るスパイダーマン（トビー・マグワイア）。地球どうしを押し返す装置があるから、両方の世界を救えると伝える。\n"
         "しかしローガンは、もし失敗したら両方が消えてしまうと考え、聞き入れない。2人は戦いになり、スパイダーマンが爆弾を止める。ローガンとウェイドは、自分たちの世界はもう助からないとあきらめかける。",
         "Spider-Man's plea",
         "Logan is stopped by this world's protector, Spider-Man (Tobey Maguire). He says his side has a system that can push the Earths apart and save both.\n"
         "Logan won't risk it: if it fails, everyone dies. They fight, and Spider-Man manages to disarm the bomb. Logan and Wade start to accept that their world is lost."),
        ("マグニートーが選んだこと",
         "そこへマグニートーが空から降りてくる。金属をあやつる力で爆弾をもう一度動くようにし、スパイダーマンの手が届かない所へ持ち上げて、街へ落とす。\n"
         "地球は自分の中へ吸いこまれるように消え、スパイダーマンも、ローガンとウェイドも、一緒に消えたように見える。X-MENの世界は助かった。しかし、罪のない人たちを世界ごと消してしまったことが、マグニートーの心に重く残る。",
         "Magneto's choice",
         "Then Magneto descends from the sky. Using his power over metal, he gets the bomb working again, lifts it out of Spider-Man's reach and drops it on the city.\n"
         "The planet collapses in on itself and is gone, and Spider-Man, Logan and Wade all seem to vanish with it. The X-Men's world is saved, but Magneto is left carrying the weight of having erased a whole world of innocent people."),
        ("野球場の空に現れた地球",
         "場面は、ファンタスティック4の世界（Earth-828）へ。4人は野球の始球式に招かれている。\n"
         "その最中、リードは空に別の地球が2つ浮かんでいるのに気づく。X-MENの世界と、アベンジャーズの世界（Earth-616）だ。このままでは3つの地球がぶつかってしまう。",
         "Earths above the ballpark",
         "On Earth-828, the Fantastic Four are at a ball game for a ceremonial first pitch.\n"
         "Reed notices two more Earths hanging in the sky: the X-Men's world and the Avengers' world, Earth-616. All three are on course to collide."),
        ("ラトヴェリアのドゥーム",
         "リードは、学生時代の友人ヴィクター・フォン・ドゥームに会いに、ラトヴェリアへ向かう。ドゥームは仮面をつけた天才科学者で、魔術も使い、この国を力で治めている。スーは、ドゥームをたよることを心配する。\n"
         "ドゥームは、ほかの地球を消すほうが早いと考えている。それでもリードの、3つとも救いたいという考えに、最後は手を貸すと答える。",
         "Doom of Latveria",
         "Reed goes to Latveria to see his old college friend, Victor von Doom: a masked genius who also commands sorcery and rules the country with an iron hand. Sue has misgivings about turning to him.\n"
         "Doom thinks destroying the other Earths would be simpler. In the end, though, he agrees to help Reed try to save all three."),
        ("3つの大砲の計画",
         "計画はこうだ。3つの地球に、リードとドゥームが一緒に作った巨大なプラズマ砲を1つずつ置く。3つの砲で、地球と地球の間の1点を同時にうち、その勢いで地球どうしを引きはなす。\n"
         "それには、ほかの2つの世界の人たちの協力がいる。そして調べるうちに、別の宇宙から来た人が、もう自分たちの世界に住んでいることが分かる。",
         "The three-cannon plan",
         "The plan: put one of the giant plasma cannons Reed and Doom built together on each Earth, then fire all three at a single point between the worlds, so the force drives them apart.\n"
         "For that they need help from the other two worlds. And along the way they discover that someone from another universe is already living on theirs."),
    ]),
    ("第2部 スティーブの帰還", "Part 2: Steve returns", [
        ("静かに暮らすスティーブ",
         "その人とは、スティーブ・ロジャースと妻のペギーだった。2人は息子のジェームズと、静かな家で暮らしている。\n"
         "ジェームズは12歳になるところ。父がキャプテン・アメリカとして戦っていたことも、両親が別の宇宙から来たことも、まだ知らない。",
         "Steve's quiet life",
         "That someone is Steve Rogers, along with his wife, Peggy. They live in a quiet home with their son, James.\n"
         "James is about to turn twelve. He doesn't know that his father once fought as Captain America, or that his parents came from another universe."),
        ("12年前、ロキが来た日",
         "スティーブは、ここに来たわけを話す。『エンドゲーム』の後、過去にもどってペギーと暮らし始めた2人のもとに、12年前、ロキがたずねてきた。\n"
         "歴史を変えた2人は、時間の流れを見張る組織TVAに追われている。ロキは2人を助けるため、もともと2人がいないこの世界へ送り出した。この引っこしが、だれも知らない所で大きな事故を起こしていたことは、後で分かる。",
         "Twelve years ago, Loki came",
         "Steve explains how they got here. After Endgame, he went back in time and began a life with Peggy. Then, twelve years ago, Loki turned up at their door.\n"
         "By changing history, they had become targets of the TVA, the organization that polices time. To protect them, Loki sent them to this world, where they had never existed. Only later do we learn that their arrival caused a terrible accident."),
        ("父の秘密",
         "ファンタスティック4とドゥームがたずねてきたことで、スティーブは、自分の昔のことをジェームズに話さなければならなくなる。\n"
         "ぶつかろうとしている地球の1つは、自分の生まれた世界だ。スティーブは仲間との間に立つために、ペギーとジェームズを家に残し、4人とドゥームに付いていくと決める。",
         "A father's secret",
         "With the Fantastic Four and Doom at his door, Steve has to tell James about his past.\n"
         "One of the Earths about to collide is the one he came from. To help bring his old friends on board, he leaves Peggy and James at home and joins the four and Doom."),
        ("ラブと約束するソー",
         "アベンジャーズの世界（Earth-616）。ソーは、娘のように育てているラブに、必ず帰ると約束して出かける。\n"
         "スコット（アントマン）も、娘のキャシーに、アベンジャーズの仕事がもう1つだけあると話して家を出る。この映画では、父と子の約束が何度も描かれる。",
         "Thor's promise to Love",
         "On the Avengers' world, Earth-616, Thor says goodbye to Love, the girl he is raising as a daughter, and promises to come home.\n"
         "Scott (Ant-Man) likewise tells his daughter Cassie he has one more job with the Avengers. Promises between parents and children run all through this film."),
        ("2つのアベンジャーズと「4」の船",
         "この世界には今、2つのチームがある。サムがまとめるアベンジャーズ（ソー、スコット、ホアキン、シャン・チー）と、エレーナがまとめるニュー・アベンジャーズ（バッキー、アレクセイ、ウォーカー、エイヴァ、ボブ）。どちらが本物かで、仲はよくない。\n"
         "そこへ別の宇宙から「4」のマークの船がやって来る。『サンダーボルツ*』の最後につながる場面だ。船にはスティーブも乗っていた。",
         "Two teams, and a ship marked \"4\"",
         "There are now two teams here: the Avengers led by Sam (Thor, Scott, Joaquin and Shang-Chi) and the New Avengers led by Yelena (Bucky, Alexei, Walker, Ava and Bob). They don't get along, and each claims the name.\n"
         "Then a ship bearing a \"4\" arrives from another universe, picking up the last scene of Thunderbolts*. Steve is on board."),
        ("なつかしい顔ぶれ",
         "スティーブは、ソー、サム、親友のバッキーと再会する。息子の話になり、ジェームズという名前がバッキー（本名ジェームズ・バーンズ）からもらったものだと分かる。\n"
         "生まれたばかりのころ体が弱く、名前を付けるのもこわかったが、病気に負けなかった子だと、スティーブは話す。",
         "Old friends",
         "Steve is reunited with Thor, Sam and his best friend Bucky. Talking about his son, he reveals that James is named after Bucky, whose full name is James Barnes.\n"
         "The baby was born so sick that they were afraid even to name him, Steve says, but he fought through it."),
        ("ウォッチタワーの話し合い",
         "ニュー・アベンジャーズの本拠地ウォッチタワーで、リードが、3つの地球の危機と大砲の計画を説明する。初めて会う人ばかりで、ほとんどの人は相手を信用していない。\n"
         "それでもソーたちの言葉もあって、みんなは力を合わせると決める。おたがいを見張る意味もこめて、チームを混ぜて分かれることになる。",
         "The Watchtower meeting",
         "At the Watchtower, the New Avengers' base, Reed explains the threat to the three Earths and the cannon plan. Most of them have never met, and there's little trust in the room.\n"
         "Still, with a push from Thor, they agree to work together. The teams are mixed, partly so that they can keep an eye on one another."),
        ("4つの組に分かれる",
         "X-MENの世界へは、リード、サム、エレーナ、シャン・チーたち。アベンジャーズの世界の海へは、スー、ベン、バッキー、ホアキン、ウォーカー、エイヴァ。ファンタスティック4の世界の大砲には、ジョニー、スコット、アレクセイがつく。\n"
         "ソーとスティーブは別の道を行く。弟ロキの身を案じるソーは、ロキがマルチバースを支えている「世界樹（ユグドラシル）」へ向かう。",
         "Four groups",
         "Reed, Sam, Yelena and Shang-Chi head for the X-Men's world. Sue, Ben, Bucky, Joaquin, Walker and Ava go to the sea on the Avengers' world. Johnny, Scott and Alexei take the cannon on the Fantastic Four's world.\n"
         "Thor and Steve go their own way. Worried about his brother Loki, Thor sets out for Yggdrasil, the world tree from which Loki holds the multiverse together."),
    ]),
    ("第3部 3つの地球と、死んだ神", "Part 3: Three Earths and a dead god", [
        ("荒れはてたX-MENの世界",
         "リードたちがX-MENの世界に着くと、そこは荒れはてた大地だった。1つ目のインカージョンを乗りこえたばかりのX-MENは、別の世界から来た人をまったく信じない。\n"
         "プロフェッサーXの学園だった屋敷で、サイクロップス、ガンビット、ナイトクローラー、ミスティークとの戦いが始まる。シャン・チーのテン・リングスとガンビットの力がぶつかり合う。",
         "The X-Men's ruined world",
         "Reed's group arrives on the X-Men's world to find a wasteland. Having only just survived one incursion, the X-Men don't trust anyone from another universe.\n"
         "At the mansion that was once Professor X's school, a fight breaks out with Cyclops, Gambit, Nightcrawler and Mystique, including a clash between Shang-Chi's Ten Rings and Gambit's powers."),
        ("プロフェッサーXが止める",
         "戦いを止めたのは、チャールズ（プロフェッサーX）だった。リードたちが3つの世界を全部救おうとしていると知り、協力を約束する。ビースト（ハンク）は、リードと一緒に大砲の準備を始める。\n"
         "マグニートーは、別の世界を消したことをくやみ、屋敷に閉じこもっていた。攻撃してきたのは相手だとしても、子どもたちに罪はなかった。その思いが消えない。",
         "Professor X steps in",
         "Charles (Professor X) puts a stop to it. Learning that Reed's group wants to save all three worlds, he promises to help, and Beast (Hank) gets to work on the cannon with Reed.\n"
         "Magneto has shut himself away in the mansion, haunted by the world he erased. Their enemies may have attacked first, but the children there had done nothing wrong."),
        ("海の王ネイモアとの話し合い",
         "アベンジャーズの世界では、スーたちがワカンダのシュリとエムバクに会い、海の国タロカンへ向かう。大砲を動かすには、ワカンダとタロカンが一緒に作った発電機の力がいるからだ。\n"
         "スーは王ネイモアと話し合い、力を借りる約束を取り付ける。大砲は海の底に置かれる。",
         "Talks with Namor, king of the sea",
         "On the Avengers' world, Sue's group meets Shuri and M'Baku of Wakanda and travels to the undersea nation of Talokan. The cannon needs the power of a generator the two nations built together.\n"
         "Sue negotiates with its king, Namor, and wins his help. The cannon is set up on the ocean floor."),
        ("世界樹で見たもの",
         "世界樹に着いたソーとスティーブが見たのは、かれかけた木と、動かなくなったロキだった。ロキは自分の体でたくさんの宇宙を束ね、1人で支え続けていた。\n"
         "だれかがロキを殺し、胸から「世界の心臓」をうばっていた。支えを失ったマルチバースは次々にこわれ、残っている宇宙は、もう3つだけだった。",
         "What they find at the tree",
         "At Yggdrasil, Thor and Steve find a withering tree, and Loki, lifeless. He had been holding countless universes together with his own body, alone.\n"
         "Someone has killed him and torn the World Heart from his chest. Without him, the multiverse has been collapsing, and only three universes are left."),
        ("こわされたTVAとメビウス",
         "2人は、時間を見張っていた組織TVAへ向かう。そこも、めちゃくちゃにこわされていた。\n"
         "がれきの中に、ロキの友人だったメビウスが1人で残っていて、何があったかを2人に話しはじめる。ここには、人々の一生を記録した映像がしまわれているという。",
         "The ruined TVA, and Mobius",
         "They go on to the TVA, which has also been smashed to pieces.\n"
         "In the wreckage they find Mobius, Loki's friend, all alone, and he begins to tell them what happened. The TVA, he says, kept records of people's whole lives."),
        ("ドゥームが失ったもの",
         "ペギーと踊った思い出の曲にさそわれて、スティーブは1つの映像の前に立つ。そこに映っていたのは、仮面をつける前のヴィクターと、妻ヴァレリア、息子マラカイの幸せな日々だった。\n"
         "12年前、ヴィクターがエネルギーの実験をしていたその時に、スティーブとペギーがこの宇宙へやって来た。その影響で装置が爆発し、妻と息子は死に、ヴィクターも顔に大けがを負った。",
         "What Doom lost",
         "Drawn by the song he and Peggy danced to, Steve stops in front of a recording. It shows Victor before the mask, happy with his wife Valeria and son Malachi.\n"
         "Twelve years ago, while Victor was running an energy experiment, Steve and Peggy crossed into his universe. The surge made the machine explode, killing his wife and son and scarring his face."),
        ("メビウスの正体",
         "ロキを殺して世界の心臓をうばい、マルチバースをこわしていたのは、協力者のふりをしていたドゥームだった。\n"
         "そして目の前のメビウスも、にせ者だった。ドゥームに仕える魔女が化けていたのだ。2人はおそわれるが、スティーブが助けに入り、ソーがストームブレイカーで魔女をたおす。2人は仲間に知らせるため、X-MENの世界へ急ぐ。",
         "Not Mobius at all",
         "It was Doom, posing as an ally, who killed Loki, took the World Heart and set the multiverse collapsing.\n"
         "And the Mobius in front of them is a fake: one of the witches who serve Doom, in disguise. She attacks, but Steve steps in and Thor kills her with Stormbreaker. The two race to the X-Men's world to warn the others."),
    ]),
    ("第4部 裏切りと、消える世界", "Part 4: Betrayal, and a world lost", [
        ("ドゥームをなぐりつけるスティーブ",
         "X-MENの世界。リードとドゥームが大砲を動かそうとしたその時、スティーブが飛びこんできて、ムジョルニアでドゥームをなぐりつける。\n"
         "ドゥームがしてきたことを知らされ、友人を信じていたリードは言葉を失う。ドゥームは、かぎりない可能性があるのにだれも責任を取らないマルチバースこそが、自分の家族を殺したのだと言い放つ。",
         "Steve strikes Doom",
         "On the X-Men's world, just as Reed and Doom are about to fire the cannon, Steve bursts in and hits Doom with Mjolnir.\n"
         "Reed, who trusted his friend, is stunned to learn the truth. Doom insists that the multiverse itself, with its endless possibilities and no one answering for them, murdered his family."),
        ("乗っ取られた大砲",
         "ドゥームは3つの大砲の操作をうばう。地球どうしを引きはなすはずの大砲が、今度は地球をこわす武器になる。アベンジャーズの世界と、ファンタスティック4の世界にある大砲は、X-MENの世界に向けられる。\n"
         "離れた3つの場所で、それぞれが大砲を止めなければならなくなった。",
         "The cannons are hijacked",
         "Doom seizes control of all three cannons. Built to push the Earths apart, they are now weapons to destroy one, with the cannons on the Avengers' and Fantastic Four's worlds turned on the X-Men's.\n"
         "In three places at once, the heroes have to stop them."),
        ("海の底の大砲を止める",
         "アベンジャーズの世界の海。ネイモアが大量の海水をあやつって大砲を包み、スーが見えないバリアで、その水をまるごと閉じこめる。\n"
         "大砲は水の中で動けなくなり、こわれる。1つ目の大砲は止まった。",
         "Stopping the cannon under the sea",
         "In the ocean on the Avengers' world, Namor drives a huge mass of water around the cannon, and Sue seals it all inside an invisible force field.\n"
         "Drowned, the cannon breaks down. The first one is stopped."),
        ("スコットにしかできないこと",
         "ファンタスティック4の世界の大砲は、中の部屋にある線を抜けば止められる。しかし通り道はとてもせまく、入れるのは体を小さくできるスコットだけだった。\n"
         "しかもドゥームのしかけで、線を抜けるのは大砲が発射されている間だけになっていた。中はものすごい熱さになる。入れば生きては帰れないと分かっていて、スコットは中へ入る。",
         "Only Scott can do it",
         "The cannon on the Fantastic Four's world can be stopped by pulling the cables in a chamber deep inside. The way in is so narrow that only Scott, who can shrink, will fit.\n"
         "Worse, Doom has rigged it so that the cables can only be pulled while the cannon is firing, in unbearable heat. Scott knows he won't come out alive. He goes in anyway."),
        ("キャシーへの電話",
         "スコットは大砲の中から、娘のキャシーに電話をかける。キャシーは、ケイト・ビショップ、カマラ・カーンと一緒にいた。\n"
         "スコットは別れの言葉のかわりに、家に伝わるスポンジケーキの作り方を、ていねいに教えはじめる。聞いているうちに、キャシーはこれがお別れだと気づく。愛していると伝えて、スコットは線を引き抜く。大砲は爆発し、スコットは帰ってこなかった。",
         "The call to Cassie",
         "From inside the cannon, Scott calls his daughter. Cassie is with Kate Bishop and Kamala Khan.\n"
         "Instead of saying goodbye, he carefully explains the family recipe for sponge cake. As she listens, Cassie understands what this is. He tells her he loves her and pulls the cables. The cannon explodes, and Scott does not come back."),
        ("センチネルの大群",
         "X-MENの世界では、ドゥームがセンチネル（ミュータントをねらう巨大なロボット）を大量によみがえらせ、屋敷をおそわせる。\n"
         "サイクロップスのかけ声で、X-MENが1つになって立ち上がる。アベンジャーズも加わって、2つの世界のヒーローが並んで戦う。マグニートーはドゥームの仮面を力ではがそうとするが、仮面は魔術で守られていて、びくともしない。",
         "The Sentinels attack",
         "On the X-Men's world, Doom revives an army of Sentinels, giant robots built to hunt mutants, and sends them against the mansion.\n"
         "At Cyclops's rallying cry, the X-Men stand as one, and the Avengers fight beside them. Magneto tries to tear off Doom's mask, but magic protects it and it won't move."),
        ("ビーストの最期",
         "残った大砲は、X-MENの世界そのものに向けられていた。ハンク（ビースト）とリードは、なんとか止めようと機械に向かう。\n"
         "しかしハンクは、リードの目の前で、ドゥームに首を折られて死んでしまう。混乱の中で、ミスティークの行方も分からなくなる。",
         "Beast falls",
         "The remaining cannon is now pointed at the X-Men's own world. Hank (Beast) and Reed struggle to shut it down.\n"
         "Doom breaks Hank's neck in front of Reed. In the chaos, Mystique goes missing too."),
        ("ナイトクローラーとサイクロップス",
         "大砲が発射され、地球がくずれはじめる。ナイトクローラー（カート）は、瞬間移動の力で仲間を次々にジェット機へ運ぶ。しかし途中でさされ、機内で息を引き取る。\n"
         "サイクロップスは1人で残る。目をおおうバイザーを外し、ありったけの光線でセンチネルの群れを押さえこんで、仲間がにげる時間を作り、ふるさとの世界と一緒に消えていった。\n"
         "X-MENで生き残ったのは、プロフェッサーX、マグニートー、ガンビットの3人だけだった。",
         "Nightcrawler and Cyclops",
         "The cannon fires and the planet starts to break apart. Nightcrawler (Kurt) teleports his friends onto the jet, but he is stabbed along the way and dies on board.\n"
         "Cyclops stays behind. He takes off his visor and holds back the Sentinels with everything he has, buying time for the others, and is lost with his world.\n"
         "Of the X-Men, only Professor X, Magneto and Gambit are left."),
    ]),
    ("第5部 最後の2つの地球", "Part 5: The last two Earths", [
        ("だれもいない家",
         "生き残ったヒーローたちは、スティーブの家に集まる。ドゥームを信じて計画を進めたことをめぐって言い合いになり、リードは自分を責める。\n"
         "そしてスティーブは、ペギーとジェームズがドゥームに連れ去られたことを知る。",
         "An empty home",
         "The survivors regroup at Steve's house. There are angry words over having trusted Doom, and Reed blames himself.\n"
         "Then Steve learns that Doom has taken Peggy and James."),
        ("2つに分かれる最後の作戦",
         "残った地球は2つ。アベンジャーズの世界と、ファンタスティック4の世界が、今にもぶつかろうとしている。\n"
         "みんなは2つに分かれる。1つは、地球どうしがぶつかるのを力ずくで食い止める組。もう1つは、ラトヴェリアにあるドゥームの城へ乗りこみ、世界の心臓を取り返す組。世界樹に心臓をもどせれば、まだ間に合うかもしれない。",
         "The last plan",
         "Two Earths are left, the Avengers' and the Fantastic Four's, and they are about to collide.\n"
         "The heroes split up. One group will physically hold the worlds apart. The other will storm Doom's castle in Latveria and take back the World Heart. If it can be returned to the tree, there may still be time."),
        ("地球を支えるシャン・チーたち",
         "シャン・チー、マグニートー、ネイモアが、迫ってくる地球を食い止める。マグニートーが空の電気をおびた層をあやつって、テン・リングスの力を何倍にも高める。ネイモアは、巨大な水の柱を押し上げる。\n"
         "1つの世界を消してしまったマグニートーが、今度は世界を守るために力を使う。",
         "Holding up an Earth",
         "Shang-Chi, Magneto and Namor brace against the approaching planet. Magneto draws on the charged upper layers of the atmosphere to boost the Ten Rings many times over, while Namor raises a vast column of water.\n"
         "The man who erased one world is now using his power to protect another."),
        ("ボブの家で",
         "エレーナ、ガンビット、プロフェッサーXは、母親の家にいるボブをたずねる。ボブの中には、すべてを暗闇にのみこむもう1人の自分「ボイド」がいる。だから、セントリーの力を使うことをこわがっていた。\n"
         "プロフェッサーXがボブの心に入り、ボイドをおさえて支える。ボブはセントリーとして空へ飛び立ち、地球を押し返しはじめる。",
         "At Bob's house",
         "Yelena, Gambit and Professor X visit Bob at his mother's home. Inside him lives the Void, another self that can swallow everything in darkness, so he is afraid to use the Sentry's power.\n"
         "Professor X enters his mind and helps him keep the Void in check. Bob takes to the sky as the Sentry and starts pushing the planet back."),
        ("黒いきりの中へ",
         "ドゥームの城があるドゥームシュタット。サム、ホアキン、シュリ、ベン、バッキーたちが正面からぶつかるが、ドゥームの周りには黒いきりが立ちこめている。\n"
         "きりに入ったヒーローは、通信がとぎれ、1人また1人と消えていく。ドゥームが魔術の入り口を開いて、別の場所へ送っていたのだ。",
         "Into the black fog",
         "At Doomstadt, Sam, Joaquin, Shuri, Ben, Bucky and others attack head-on, but Doom is wrapped in black fog.\n"
         "One after another, the heroes who enter it go silent and disappear. Doom is sending them elsewhere through magical portals."),
        ("父オーディンの力",
         "ソーは、亡くなった父オーディンに祈る。すると父の声が答え、「オーディンフォース」という大きな力がソーにさずけられる。\n"
         "力を得たソーは、スティーブ、スーと一緒に城の中へ入る。スーは、いなくなった家族をさがしている。",
         "Odin's gift",
         "Thor prays to his late father, Odin. Odin's voice answers, and Thor is granted a tremendous power: the Odinforce.\n"
         "Charged with it, he enters the castle with Steve and Sue, who is searching for her missing family."),
        ("地下に並ぶヒーローたち",
         "城の地下で、スーは、止まった時間の中に閉じこめられたワンダ（スカーレット・ウィッチ）を見つける。ドゥームは、マルチバース中から強い者を集め、その力をうばっていた。いちばん手ごわかったのはワンダだったという。\n"
         "明かりがつくと、さらに大勢が並んでいた。ハルク、キャプテン・マーベル、モニカ、ドクター・ストレンジ、ウォン、スパイダーマン（トム・ホランド版の姿）、きりに消えた仲間、夫リードと息子フランクリン。最初の戦いで消えたはずのローガンとウェイドもいる。",
         "The hall beneath the castle",
         "Beneath the castle, Sue finds Wanda (the Scarlet Witch) frozen in stasis. Doom has been collecting the most powerful beings in the multiverse and taking their abilities. Wanda, he says, gave him the most trouble.\n"
         "The lights come up on many more: Hulk, Captain Marvel, Monica, Doctor Strange, Wong, Spider-Man (Tom Holland's), the friends lost in the fog, Sue's husband Reed and their son Franklin. Even Logan and Wade, who seemed to die in the opening, are here."),
        ("スーの怒り",
         "家族をうばわれたスーは、見えないバリアでドゥームの息を止め、本気で殺そうとする。ドゥームは追いつめられる。\n"
         "しかし、あと少しの所で魔女たちが現れ、スーも夫のとなりで動けなくされてしまう。",
         "Sue's anger",
         "Her family taken from her, Sue cuts off Doom's air with a force field, fully ready to kill him, and nearly does.\n"
         "At the last moment his witches appear, and Sue is frozen beside her husband."),
    ]),
    ("第6部 ドゥームの世界", "Part 6: Doom's world", [
        ("玉座の間の戦い",
         "玉座の間で、ソーとスティーブがドゥームに立ち向かう。オーディンフォースの力をまとった武器で、2人は何度もドゥームに攻撃を当てる。\n"
         "しかしドゥームは魔術でスティーブを城のてっぺんへ運び去る。そこには、死んだ妻と息子のための墓がある。玉座の間には、ソーとドゥームだけが残る。",
         "The throne room",
         "In the throne room, Thor and Steve take on Doom with weapons charged by the Odinforce, landing blow after blow.\n"
         "But Doom's magic carries Steve off to the top of the tower, where a monument to his dead wife and son stands. Thor and Doom are left alone."),
        ("仮面の下の顔",
         "ソーは圧倒的な力でドゥームを追いつめ、ついに仮面をはがす。その下にあったのは、死んだはずのトニー・スタークと同じ顔だった。\n"
         "ソーは思わずスタークと名前を呼び、手を止める。ドゥームは、何千人ものスタークをほうむってきたと言い、そのすきに、魔術でソーの胸をうちぬく。",
         "The face under the mask",
         "Thor overpowers Doom and finally rips off the mask. Beneath it is the face of Tony Stark, who died years ago.\n"
         "Thor says the name \"Stark\" and hesitates. Doom answers that he has buried thousands of Starks, and in that opening he blasts a hole through Thor's chest."),
        ("ソーの死",
         "ソーはストームブレイカーにすがるようにくずれ落ちる。必ず帰ると約束したラブのことを思いながら、息を引き取る。\n"
         "戦って死んだソーは、勇敢な戦士が行くというヴァルハラへのぼっていく。",
         "Thor's death",
         "Thor sinks down, clinging to Stormbreaker, and dies thinking of Love and his promise to come home.\n"
         "Having fallen in battle, he passes on to Valhalla, the resting place of brave warriors."),
        ("落ちていくセントリー",
         "同じころ、ボブの家。ボブの母親だと思っていた人は、魔女が化けた姿だった。魔女はエレーナとガンビットに大けがを負わせ、プロフェッサーXをおそう。\n"
         "心のつながりを断たれて、セントリーは力を失う。支えていた者たちももう止められず、最後の2つの地球がぶつかりはじめる。プロフェッサーXは死んだとする資料が多いが、ボブたちがどうなったかは、はっきり描かれない。",
         "The Sentry falls",
         "Meanwhile, at Bob's house, the woman they took for his mother turns out to be another witch. She badly wounds Yelena and Gambit and attacks Professor X.\n"
         "With the mental link cut, the Sentry loses his power. The others can't hold on, and the last two Earths begin to collide. Most accounts count Professor X as dead, but the film doesn't clearly show what becomes of Bob and the others."),
        ("持ち上がらないムジョルニア",
         "墓の前で、ペギーの姿をした者がスティーブを責める。自分の幸せを選んだせいで、どれだけの人が苦しんだのかと。これも魔女が見せているものだった。\n"
         "そこへ、ソーの血がついたストームブレイカーを手にしたドゥームがやって来る。友の死をさとったスティーブはムジョルニアを呼ぶが、ハンマーは来ない。スティーブはもう、持つのにふさわしい者ではなくなっていた。",
         "Mjolnir doesn't come",
         "At the monument, someone who looks like Peggy berates Steve: how many have suffered because he chose his own happiness? This, too, is a witch's doing.\n"
         "Then Doom arrives, carrying Stormbreaker stained with Thor's blood. Realizing his friend is dead, Steve calls for Mjolnir, but the hammer doesn't come. He is no longer worthy of it."),
        ("うばわれた息子",
         "スティーブはドゥームにあやまり、自分の命を差し出そうとする。しかしドゥームは、新しい世界を作る術には、けがれのない心を持つ者の命がいると言う。\n"
         "選ばれたのは、息子のジェームズだった。ドゥームは、自分が味わった苦しみをスティーブにも味わわせるため、その目の前でジェームズをいけにえにする。ジェームズは光になって、世界の心臓に吸いこまれる。",
         "The son taken",
         "Steve apologizes and is ready to give his own life. But the spell to make a new world, Doom says, needs someone pure of heart.\n"
         "He has chosen James. To make Steve feel the pain he felt, Doom sacrifices the boy before his father's eyes. James turns to light and is drawn into the World Heart."),
        ("バトルワールド",
         "2つの地球がぶつかり、最後の宇宙も消える。その残がいから、ドゥームは自分だけの新しい世界「バトルワールド」を作り上げる。\n"
         "白と金の宮殿で、真っ白なよろいを着たドゥームが玉座にすわる。新しい世界の神であり皇帝、「神帝ドゥーム」だ。そばには、すっかり様子の変わったファンタスティック4がひかえ、リードが人々に、ドゥームのすばらしさを説いている。集められた者たちは、新しい記憶と新しい役目をあたえられていた。",
         "Battleworld",
         "The two Earths collide and the last universes are gone. From the remains, Doom builds a new world of his own: Battleworld.\n"
         "In a palace of white and gold, he sits on the throne in pure white armor as God Emperor Doom. The Fantastic Four stand beside him, strangely changed, and Reed preaches to the crowd about his greatness. Those Doom collected have been given new memories and new roles."),
        ("闘技場のスティーブ",
         "スティーブは生きていた。髪を短く切られ、闘技場で戦わされる剣闘士にされている。\n"
         "ほかの人とちがい、スティーブだけは元の記憶を残されていると見られている。息子を失ったことを覚えたまま生きることが、ドゥームのあたえた罰だった。",
         "Steve in the arena",
         "Steve is alive, his hair cropped short, made to fight as a gladiator.\n"
         "Unlike the others, he appears to have kept his real memories. Living on with the knowledge of losing his son is the punishment Doom has chosen for him."),
        ("帰ってきた宇宙船",
         "映画の最初に逃げ出した小さな宇宙船が、バトルワールドに落ちてくる。船には「スターク・ソリューションズ」の文字。\n"
         "『アイアンマン』でも使われたAC/DCの「Back in Black」が流れ、中で眠っていた男が目を開ける。別の宇宙のトニー・スタークだった。ここで映画は終わる。",
         "The ship comes back",
         "The small ship from the opening crash-lands on Battleworld. Its side reads \"Stark Solutions.\"\n"
         "AC/DC's \"Back in Black,\" the song that opened Iron Man, starts to play, and the man asleep inside opens his eyes: a Tony Stark from another universe. The film ends there."),
        ("エンドクレジットの途中",
         "プロフェッサーXを演じ、2026年10月に亡くなったパトリック・スチュワートへの追悼の言葉が流れる。この映画が最後の出演作になった。",
         "Mid-credits",
         "A tribute to Patrick Stewart, who played Professor X and died in October 2026. This was his final film."),
        ("エンドクレジットの後（INFINITY VISIONの上映だけ）",
         "恐竜がいる荒れた土地で、恐竜に乗ったレッドハルクの群れがほえている。数秒ほどの短い映像で、INFINITY VISIONという上映形式だけで観られる。\n"
         "最後に、神帝ドゥームが『アベンジャーズ／シークレット・ウォーズ』で帰ってくるという文字が出る。",
         "After the credits (Infinity Vision screenings only)",
         "In a wild land of dinosaurs, a horde of Red Hulks roar from the backs of their mounts. It lasts only seconds and is shown only in Infinity Vision screenings.\n"
         "The closing text says God Emperor Doom will return in Avengers: Secret Wars."),
    ]),
    ("まとめ（結末までのネタバレ）", "Summary (spoilers through the ending)", [
        ("ドゥームの計画と結末",
         "12年前、スティーブとペギーがEarth-828へ移ってきた影響で、ドゥームの実験が爆発し、妻と息子が死んだ（第3部）。ドゥームはマルチバースそのものをにくみ、ロキを殺して世界の心臓をうばい、宇宙を次々にこわしていった。\n"
         "協力者のふりをして3つの世界に大砲を置かせ、それを乗っ取ってX-MENの世界を消す（第4部）。最後に残った2つの地球をぶつけ、世界の心臓とジェームズの命を使って、自分の世界バトルワールドを作った（第6部）。この映画は、ドゥームの勝ちで終わる。",
         "Doom's plan and how it ends",
         "Twelve years ago, Steve and Peggy's arrival on Earth-828 made Doom's experiment explode, killing his wife and son (Part 3). Coming to hate the multiverse itself, he killed Loki, took the World Heart and set universe after universe collapsing.\n"
         "Posing as an ally, he had cannons placed on three worlds, then hijacked them and destroyed the X-Men's (Part 4). He let the last two Earths collide and used the World Heart and James's life to build his own world, Battleworld (Part 6). Doom wins."),
        ("スティーブが失ったもの",
         "スティーブは、『エンドゲーム』の後にやっと手に入れた家族との暮らしが、ドゥームの家族をうばっていたことを知る（第3部）。\n"
         "ムジョルニアを持つ資格も、友人のソーも、息子のジェームズも失い、闘技場の剣闘士にされた（第6部）。",
         "What Steve loses",
         "Steve learns that the family life he finally won after Endgame had cost Doom his own family (Part 3).\n"
         "He loses his worthiness to lift Mjolnir, his friend Thor and his son James, and ends up a gladiator in the arena (Part 6)."),
        ("死んだ人たち（話の順に）",
         "・スパイダーマン（トビー・マグワイア版）（第1部）：自分の世界を守ろうとしたが、マグニートーに爆弾を落とされ、世界と一緒に消える。\n"
         "・ロキ（第3部で発見）：ドゥームに世界の心臓をうばわれて殺されていた。\n"
         "・ヴァレリアとマラカイ（第3部の回想）：12年前の実験の爆発で死んだ、ドゥームの妻と息子。\n"
         "・スコット・ラング（アントマン）（第4部）：大砲を中から止めるため、自分から残って死ぬ。\n"
         "・ビースト（第4部）：大砲を止めようとしていた時、ドゥームに首を折られる。\n"
         "・ナイトクローラー（第4部）：仲間を逃がす途中でさされ、ジェット機の中で死ぬ。\n"
         "・サイクロップス（第4部）：1人で残ってセンチネルを食い止め、世界と一緒に消える。\n"
         "・ソー（第6部）：仮面の下の顔を見てためらったすきに、ドゥームに胸をうちぬかれる。\n"
         "・ジェームズ（第6部）：新しい世界を作るためのいけにえにされる。\n"
         "プロフェッサーXも、魔女におそわれて死んだとする資料が多い（第6部）。",
         "Who dies (in story order)",
         "• Spider-Man (Tobey Maguire's) (Part 1): tries to save his world, but Magneto drops the bomb and he is lost with it.\n"
         "• Loki (found in Part 3): killed by Doom, who took the World Heart.\n"
         "• Valeria and Malachi (flashback in Part 3): Doom's wife and son, killed in the explosion twelve years ago.\n"
         "• Scott Lang (Ant-Man) (Part 4): chooses to stay inside the cannon to stop it.\n"
         "• Beast (Part 4): Doom breaks his neck as he tries to shut down the cannon.\n"
         "• Nightcrawler (Part 4): stabbed while getting the others out, he dies aboard the jet.\n"
         "• Cyclops (Part 4): stays behind to hold off the Sentinels and is lost with his world.\n"
         "• Thor (Part 6): hesitates at the face beneath the mask, and Doom blasts him through the chest.\n"
         "• James (Part 6): sacrificed to create the new world.\n"
         "Most accounts also count Professor X, attacked by a witch, among the dead (Part 6)."),
        ("生きているか分からない人たち",
         "・ミスティーク（第4部）：X-MENの世界で行方が分からなくなった。\n"
         "・ボブ、エレーナ、ガンビット、シャン・チー、マグニートー、ネイモア（第6部）：地球がぶつかる時、その場にいた。その後は描かれない。\n"
         "・キャシー、ケイト、カマラ：スコットの電話の場面の後、どうなったかは描かれない。",
         "Whose fate is unknown",
         "• Mystique (Part 4): goes missing on the X-Men's world.\n"
         "• Bob, Yelena, Gambit, Shang-Chi, Magneto and Namor (Part 6): there when the Earths collide; we don't see what follows.\n"
         "• Cassie, Kate and Kamala: not accounted for after the scene of Scott's call."),
        ("ドゥームに集められた人たち",
         "ワンダ、ハルク、ドクター・ストレンジ、ウォン、キャプテン・マーベル、モニカ、スパイダーマン（トム・ホランド版の姿）、ローガン、ウェイド。さらに、城で消えたサム、バッキー、シュリたちと、リード、スー、フランクリン、ペギー（第5部〜第6部）。\n"
         "死んだのではなく、止まった時間の中に閉じこめられていた。次の『シークレット・ウォーズ』で、もどってくるかもしれない。",
         "The people Doom collected",
         "Wanda, Hulk, Doctor Strange, Wong, Captain Marvel, Monica, Spider-Man (Tom Holland's), Logan and Wade; plus Sam, Bucky, Shuri and others who vanished at the castle, along with Reed, Sue, Franklin and Peggy (Parts 5–6).\n"
         "They weren't killed but frozen in stasis, so they may return in Secret Wars."),
    ]),
]
