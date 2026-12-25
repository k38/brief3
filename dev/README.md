# 源平合戦 開発用ファイル

公開中のゲーム（リポジトリ直下の `index.html`）の元になるファイル一式です。
「アレクサンドロス東征記」（k38/brief2）のしくみをコピーし、場面・台本・戦闘データを取りのぞいて作りかえました。

## ファイル
| ファイル | 内容 |
|---|---|
| `src.html` | ゲームの全ソース（1ファイル）。陸地データの所だけ `%%LAND%%` |
| `build.py` | `geo/land.txt` を埋めこみ、`index.html`（公開用）と `test.html`（テスト用）を作る |
| `three.local.js` | three.js r149。`test.html` 用（公開用は CDN） |
| `geo/ext2.js` | 日本の陸地データを作る（`npm install` のあと `node ext2.js`）。範囲は経度127.5〜146.5、緯度30〜43.6。細かい land-10m を使用 |
| `tests/` | Playwright のテスト |

曲（`../bgm/`）：`ink.mp3`＝物語「源平合戦」（Banners at the Capital Gate）、`shields.mp3`＝戦闘「合戦」（Beneath the Golden Grass）。どちらも終わりの約1秒の無音を切ってある。`marble`（政敵）・`victory`・`defeat` は仮。

## ビルドと確認
```
python3 build.py                # index.html と test.html
node --check /tmp/g.js          # 文法チェック
python3 -m http.server 8765     # このフォルダで起動
```
公開：`index.html` をリポジトリ直下にコピーして push。

### テスト（390×760）
- `shots.py 場面,変化,ミリ秒 ...` 場面の写真（`/tmp/a_場面_変化.png`）
- `story.py 章番号 [pre|post]` 物語を通して遊ぶ。1画面ごとに写真（`/tmp/st_…`）。作業はまちがいも選んでから正解へ
- `bot.py 章番号 [attack|fire]` 戦闘を最後まで自動で遊ぶ。GPUのない環境では描画がおそいので、`window.__nodraw=1` で描画を止めている
- `rec.py` 記録の写真、`sheet.py 出力.png 写真...` 写真を1枚にならべる

## 東征記から変えた所
- **人は全員 -z が正面**（貴族・僧・女房も同じ。東征記の「トガは +z」はなくした）。建物は +z が正面、船のへさきは -z。
- **部品をまとめる `baked(名前, 作る関数)`**：人・馬・建物を1つの形にまとめ、色を頂点に入れる。1人が1回の描画ですむ。同じ名前は使い回すので、形を変えるときは名前も変える。
- `soldier('種類:姿勢')`：種類は `YK`（大鎧）、`RT`（徒歩の郎党）、`KG`（貴族）、`BZ`（僧）、`HT_`（ふつうの人）、`so` 僧兵、`jo` 女房。姿勢は `:ride` 馬上、`:draw` 馬上で左へ弓を引く、`:sit` すわる。新しい武将は `YK` に色を足す（`od` 縅の色、`dk` こい色、`tp` 上の段、`hk` 直垂、`kw` くわがた）。
- `horse(毛色)`・`rider(種類, 毛色, {deco, flag, draw})`、`gallop(馬, 時計, 大きさ)` で足が動く。
- 建物など：`shindenB` 寝殿造、`rokaB` 渡り廊下、`tsuiji` 築地塀、`monB` 門（`userData.open(0〜1)`）、`noka`、`yagura`、`itabei`、`toB(重)` 塔、`soriB` 反り橋、`wabune` 和船、`mikoshi`、`hata('w'|'r')` 旗、`tate` 楯、`kagari` かがり火、`pine`、`sakura`。
- 場面は `SCN` に登録し、`scRet({g,cams,on(v),update})` を返す。`cams` は `[見る点x,y,z, カメラのずれx,y,z]`。変化が変わるときは暗転する（`same(a,b)` が真なら暗転しない）。
- 地図は1度＝3（`MK`）。画面が縦長なので、東西に広い所は `PAN` で動かす。
- セーブは localStorage `genpei_v1`、デバッグは `?debug=1`。

## ふりがな（記録）
- 関係図の名前の上に出すよみは、`PEOPLE` の `y`（例：`y:'みなもとの よしとも'`）。人物を足すときは必ず書く。
- 人物・関係・出来事の説明文は、`YOMI`（漢字:よみ）にある言葉に自動でふる。1枚の中で同じ言葉は1回だけ。新しい人名・地名・むずかしい言葉はここに足す。
- `rec.py` は、関係図の文字の重なりとはみ出しも調べる（`[]` なら問題なし）。

## 戦闘の設定（BATTLES）
- 部隊：`sk` 種類、`cav:1` 騎馬（`col` 毛色）、`ban` 旗、`ld:1` 大将（となりの味方 攻+2。味方なら退くと負け）、`big:1` 1人で大きく、`ridge` 退けたい相手（オレンジの輪。全員退けると勝ち）、`pila`＋`sling` 矢の数（2マス先、反撃なし）、`shield` 楯（守+2。2部隊でかこむとはずれる）、`mode` wait/hold/atk/snipe。
- `mode:'snipe', rng, bow`：動かず、毎ターン `rng` マス先まで射る。となりに敵がいればふつうに戦う（為朝）。
- `burn`：`F.perm` になると、`Y`（屋敷）のとなりから「火をつける」。`onBurn` のあと `burnT` ターンで `F.fall`＝勝ち。
- `duel:[[id,id,会話]]`：その2人がはじめて戦うときの会話。
- `capt`・`stakes`・`night`・`holdT`・`lurk` など、東征記のしくみもそのまま使える（brief2 の `dev/README.md`）。
- **守って進む戦い**（第2章「三条殿の夜討ち」）：`vipAt` 出口のマス文字、`onVip` 味方が `z` に入ったときに1回よばれる（牛車などを `spawnU` で出す）、`vipLose` 守る相手がやられたときの文、`vipHist` そのときの「この時代」、`fallT` 着いたときの会話。守る部隊は `vip:1, noatk:1, cart:1`。`needCapt:true` にして、敵の全滅だけでは勝たないようにする。
- `fail:{unrest:{hist},senate:{msg,hist}}`：評価が低いときの文を章ごとに変える（書かなければ第1章の文）。
- `CHART[章].as`：その章だけ、人物のよび名・よみ・立ち絵を変える（後白河天皇→後白河上皇）。`CHART` は章番号の順にならべる。
- 牛車は `gissha()`。`userData.wh` の車輪を回す。
- **せめてから、にげる戦い**（第3章「六波羅の戦い」）：`vipWho:'hero'` でその人だけが `z` に入ると `onVip` がよばれる。`onVip` の中で大将に `vip:1` をつけると、`vipAt` のマスまで行けば終わり。`flee:true` 終わっても敵はにげない、`winH` 結果の見出し（「落ちのびた」）、`minR` 戦意がこれより低いと失敗（ふつうは .4）。
- 新しい場面：`dairi`（kensa/tai/oi）、`roku`（tsuku/kawa）、`yukimiti`（雪の山道。第4章でも使う）、`shinden:mik`。
- 記録は、開いたとき、進めている章（`CURCH`）の関係図を出す。出来事もその章の見出しまで送る（`recTop`）。章の外（タイトル）からは、いちばん新しい章。
- 作業の近道：`wkAsk(D,問い,説明,[{k,n,svg}],{k:まちがいのわけ})` で3択、`wkOk(D,大きな字,説明)` で正解の画面（第4章で使用）。作業の前の場面に、答えが見えていないか注意する。
- 戦いのない章は `battle:null`。`did` と `learn` があれば「完」のカードが出る。
- 新しい場面：`yukimura`（aoh/mura/toku）、`noma`（base/kara）、`izu`、`yukimiti:hagure`・`yukimiti:tokiwa`、`shinden:yor`・`shinden:tki`。
- 第5章の新しい場面：`itsuku`（厳島）、`owada`（umi/base）、`machi`（base/kaburo/hei＝平氏の軍。都の昼の大路として使える）、`shinden:daj/nyu/kis/sis`。部品：`soubune()` 宋の船、`toriiB()` 海の鳥居。
- `CHART[章].as` には、よび名のほか `por`・`k`・`t` も書ける（清盛が僧のすがたになるなど）。
- 一騎打ち（第6章）：作業 `benkei` が場面 `gojo` の `api`（reset/pose/hit/fin）を動かす。「構えを見てえらぶ → `wkGauge` で間合い」。ほかの一騎打ちにも同じ形が使える。`api` の動きだけ見るときは `test.html` で `window.__scenes.gojo.api.fin()`。
- 第6章の新しい場面：`kurama`（yama/yoru）、`gojo`（base/fue/tatakai/kou）、`hiraizumi`（base/uma。第19章でも使える）、`shinden:hide`、`kumano:tabi`、`machi:syonin`。
- 守りぬく戦い（第7章）：`holdT:7`＋`holdTalk`（7ターン守ると終わり）。`bLose`・`bHist` は `B` のマスに敵が入ったときの文。`onTurn` で援軍を出す（`F.turn` はもう進んでいる）。まっすぐ進む敵は `mode:'goal', goal:[x,y]`。橋げたのマス `k` は、騎馬は通れず、`mon:1` の部隊はふつうに進める。
- 守る戦いは、何もせずターン終了だけでも負けるかを確かめる（ターン終了だけを押す bot で試す）。
- 第7章の新しい場面：`uji`（base/hasi）、`byodo`（base/kara）、`izu:fumi`、`kurama:mii`、`shinden:moti`。
- はじめから大将をにがす戦い（第8章）：大将に `vip:1`、`vipAt:'u'`、`onVip:async()=>{}`。`thinF:true` で林のマスの木を小さくする（部隊がかくれない）。
- 第8章の新しい場面：`izu:hojo`・`izu:yoru`、`isibasi`（jin/hora）、`bousou`（fune/gun/kama＝白い旗の大軍。源氏の行軍に使える）。
- 地図の矢印は、2本以上あると書いた順に1本ずつ出る（`grp` が `seq` を自動でつける）。`userData.at=n` をつけた輪は、n本めが着いたときに出る。矢印は山にかくれない。
- 作業（`work`）が終わると、作業の画面のまま暗転し、前の会話は出さない（`tl.hid`）。
- 待ちぶせの戦い（第9章）：敵を2マスはばの道にならべ、3ターン目に `onTurn` で敵のうしろへ味方を出す。
- 第9章の新しい場面：`fujikawa`（kai/jin/tori＝水鳥/asa）、`kisegawa`（mon/waka/tai/kokuhu＝白い陣幕。頼朝の陣に使える）。
- 場所の名前（`tag` の2つめ）は9文字くらいまで。長いと「…」で切れる。
- 牛がかけぬけるしくみ（第10章 `usiKR`）：前のターンに `F.band=[x0,x1,y0,y1,色]` で通る列を光らせ、つぎの `onTurn` で走らせる。列にいる部隊は体力がへり、楯がはずれる（たおれはしない）。
- 第10章の新しい場面：`kiso`（yama/wakare/hideri＝ひでりの村）、`kurikara`（jin/usi/asa＝霧の谷/some＝海べの平氏/ike）。部品：`usiM()` 松明をつけた牛、`tomoeM()` 巴。
- 海の戦い（第11章）：部隊に `ship:1` をつけると船に乗る。海のマスは `O`、島は `K`。`link:true` で、となりに味方の船があると「つないだ船」（守+2）。水面は `water` を y=-.09 に置く（0だとマスがかくれる）。船のゆれは `sceneMZ`。
- 日食（第11章）：`eclipseFx()` と `turnMZ`。敵の `mode`・`atk` を2ターンだけ変えて、元にもどす。`cur.dark(0〜1)` で戦場を暗くする。
- 第11章の新しい場面：`miyako`（hi/wakare/mon/uta）、`yasima`（第15章でも使える）、`mizusima`（oki/nis/kati）、`machi:hei2`＝義仲の軍。部品：`funeNi([[人,z,向き,大きさ]],{hat,yak})` 人の乗った船。
- 川の流れ（第12章 `flowU2`）：川のマス `r` にいて、左どなりに味方がいない部隊は、ターンの変わり目に右へ1マス流され、体力が2へる。
- `captN:2`・`captPop`：`capt` のマスに2部隊が着くと勝ち（1部隊めが着くと `captPop` の文が出る）。
- 作業の中で場面を変えるときは `show('場面','変化')`（第12章 `senjin`）。
- 第12章の新しい場面：`uji2`（base/uma/wataru）、`awazu`（gosyo＝御所の門の義経/wakare/kori/kara）。
- ねむっている敵（第13章）：部隊に `mode:'sleep', m1:'起きたあとの mode'`。動かず、反撃せず、攻撃は+3。戦いの音で2マス以内が目をさます（`wakeU`）。
- 第13章の新しい場面：`mikusa`（jin/hi/asa）、`yama`（yuki/uma/ie/ie2/gake＝がけの上）、`iti`（siro＝福原の陣/hama＝法要）。部品：`kidoB()` 木戸、`sakamogi()` 逆茂木。第14章でも使える。

- 第14章の新しい場面：`saka`（ue＝がけの上/oti＝かけ下りる/seoi＝馬をせおう重忠。坂は `T` をかたむけ、`TW` で横から見せる）、`suma`（kido＝夜明け前の木戸/hama＝船へにげる人びと/atu＝敦盛と直実/fue＝笛）。
- 第14章の戦い：`climb:1` の味方だけが がけ `v` を通れる。`u`（木戸のうらがわ）に味方が着くと `turnIN` で3部隊ふえる（`F.kido`）。
- `place(もの,x,y,z,向き,大きさ)` は大きさを上書きする。`rock()` は `place` のほうに大きさを書く。

- 第15章の新しい場面：`arasi`（minato＝夜の港/umi＝大波の船/katu＝朝の浜）、`yasima2`（kake/uma/ogi＝浜の与一/iru＝海の中の与一/tobu＝まい上がる扇/mai＝扇のない船/yumi＝弓流し）。部品：`ougi()` 赤い扇。
- オレンジの輪（`ridge`）の敵を全員退けると勝ち：戦いに `routT` があるときだけはたらく（第15章のときに直した。それまでは敵全員をたおすまで終わらなかった）。bot で、輪の敵が消えたターンに終わるかを見る。
- `wp(x,y)` は整数だけ。まん中を使うときは `wp(0,7).z+.5`。

- 第16章の新しい場面：`dan`（kuma＝熊野/gen＝源氏の船/hei＝平氏の船/kara＝唐船/tobi＝とびうつる義経/sizu＝戦いのあとの海/kai＝浜）、`kisegawa:kama`（義経のいない鎌倉の頼朝）。部品：`toriG(色)` にわとり。
- 潮の流れ（第16章 `tideDN`）：ターンごとに全部の船が1マス動く（`F.tide`）。`rev:true` の戦いは、`F.rev` が立つまで「輪の敵を全員退けると勝ち」を調べない。部隊の `kara:1` は唐船の形。
- `mode:'hold'` は1マスだけ動く。まったく動かさないときは `'wait'`。

- 第17章の新しい場面：`kosi`（腰越の浜）、`hori`（hiru＝昼の屋敷/yoru＝夜の静と義経/deru＝都を出る朝）。人の種類 `szk` 静御前、`yki` 行家。
- 守りぬく戦い（`holdT`）に `routT` を足すと、「○ターン守る」か「輪の敵を退ける」のどちらでも勝てる（第17章）。

- 第18章の新しい場面：`nige`（hama＝嵐のあとの浜/yosi＝吉野の別れ/oku＝雪のおく山）、`turu`（suwaru/mai＝舞う静/ato＝静のいない舞殿）、`ataka`（seki/yomi＝勧進帳/umi＝浜）。人の種類 `bky` 山伏の弁慶、`yny` 荷物持ちの義経、`tgs` 富樫。
- `soldier()` の背の高さは、大きさ1のとき約0.6（女房は約0.5）。かさや持ち物は、それに合わせて置く。
- 戦いのない章は `rec.py` の `seen` に `story章番号:1` を足す。

- 第19章の新しい場面：`taka`（toko＝秀衡の遺言/yasu＝なやむ泰衡/yakata＝衣川の館/ben＝弁慶/kawa＝だれもいない川/kon＝金色堂と頼朝/kusa＝夏草と芭蕉）。部品：`konjikiB()` 金色堂。戦い `koromo` の `hero` は弁慶（義経は戦わない）。

- 終章の新しい場面：`syu`（ohara/biwa/ima＝玉入れ）、`turu:masa`（政子だけ）。`map:fin` で地図がズームアウトして雲が閉じる。`WORKS.katari` は正解のない問い。
- 終章まで完成（序章＋19章＋終章）。のこり：政敵・勝利・敗北の曲の差し替え、iPhone の実機での確認。

- 富士山は `fujisan(半径,高さ,色,雪の色)`（頂上は平らで、くぼみがある）。地図では `PEAKS` の5つめの数字が、頂上を平らにする広さ。
- 戦いの言い合い（`duel`）は、はじめの行の文が同じなら、だれが戦っても1つの戦いで1回だけ出る。

- 「政敵」の曲（`bgm:'senate'`）は、味方のはずの人が、うらぎりや、おとしいれることをたくらむ場面だけに使う（km さんの決定、12/24）。悲しい場面には使わない（物語の曲のまま）。

- **動かすのは、いつも源氏の側**（km さんの決定、12/24）。第11章の水島は、平氏側から源氏側（若い兵の船をにがす戦い）に作り直した。平氏の側から描くのは、別タイトル「平家物語」で。前の版の中身は commit 208bb0f の CH11 と `mkUnitsMZ` にある。場面 `miyako:wakare/mon/uta`・`yasima`・`mizusima:oki/kati` は、いまは使っていないが、そのときのためにのこした。
- 海の戦いで `link:true` は味方、`link:'e'` は敵の船が「つないだ船」になる。船は `u`（浜の出口）へ入れる。

- 第2・3・5章の作業も源氏の側にそろえた（12/25）：第2章 `abeno`（義平の待ちぶせ案）、第3章 `nukedasi`（義朝が、天皇のぬけ出し方をつきとめる）、第5章 `minato`・`boueki`（伊豆の頼朝が、都からの手紙を読む。場面 `izu:yomi`）。前の版は commit 70303f7。
- 章のはじめは、題名のうしろで、はじめの行の `場面:変化` をそのまま先に出す（`runChapter`）。変化を落とすと、違う場面が見えてから暗転してしまう。地図だけは、カメラを動かすため変化なしで出す。
- 新しい作業を足すときは、同じ名前の `WORKS.○○` がもうないか確かめる（あとに書いたほうで上書きされる）。

## 章を1つ足すときの手順
1. km さんがチャットで伝えたことを先に直す。
2. 資料「試作13_源平合戦」の章の計画で、つぎの章を確かめる。史実を検索で確かめる。
3. `python3 tools/ed.py 編集.py` で `src.html` を直す（編集ファイルの中は `r('旧','新')`。旧が1つに決まらないと `!!` が出る）。物語、作業、戦い、立ち絵、場面、地図、人物・関係図（よみは必ず）、出来事、`YOMI`、前の章の `next` を足す。
4. `python3 build.py`、`node --check /tmp/g.js`、`tests/` の shots・story・rec・bot（戦いのある章）。写真を目で見る。前の章の戦いのしくみを変えたら、その章の bot も動かす。
5. エラーや、勝てない戦いがあるときは push しない。
6. `index.html` をリポジトリ直下へコピー、README を直して push。アーティファクトと資料「試作13」を更新。

気をつけること：答えを作業の前に見せない。同じ操作は3回まで。死や処刑は短く静かに。相手を悪として描かない。伝説は「伝えられる」。人や馬を後ろ向きにしない。ひらがな多め。k38/brief と k38/brief2 には手を入れない。
