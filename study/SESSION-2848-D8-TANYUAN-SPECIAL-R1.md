# SESSION-2848｜《探原》三卯伏吟究竟是卯子午还是卯午子

[复算数据](data/tanyuan-special-2848-r1.json) · [研究脚本](research/tanyuan-special-2848-r1.py) · [测试](../tests/test_tanyuan_special_2848.py) · [两表原读及定位](SESSION-2847-D8-TANYUAN-FULL-TABLE-R1.md)

**按袁书表法，丁卯、己卯、辛卯三日伏吟均取卯子午。** 两本都在两处小注间自相抵牾。若只凭一句「末取中衝」，卯午子也合，因为子午互冲。能判顺序的是初刑取中、伏吟节明列三支，以及总表中六次具体排印。

## 同一书中四层证据

| 层次 | 五版与158幅本 | 读得和能证明的事 |
|---|---|---|
| 一般刑序 | [55起](https://upload.wikimedia.org/wikipedia/commons/7/73/NLC416-12jh005312-44906_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=55)、[43起](https://upload.wikimedia.org/wikipedia/commons/6/63/NLC416-12jh003129-43598_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=43) | 卯刑子，子刑卯。若只递刑得卯子卯，这是检验用的推算，书中未在这三格这样排 |
| 伏吟按语小字 | [56](https://upload.wikimedia.org/wikipedia/commons/7/73/NLC416-12jh005312-44906_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=56)、[44](https://upload.wikimedia.org/wikipedia/commons/6/63/NLC416-12jh003129-43598_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=44) | 初卯中子，子虽不自刑，仍取其冲午为末 |
| 总按末小字 | [60](https://upload.wikimedia.org/wikipedia/commons/7/73/NLC416-12jh005312-44906_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=60)、[47](https://upload.wikimedia.org/wikipedia/commons/6/63/NLC416-12jh003129-43598_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=47) | 均作卯午子，且有「名雖自信、而類杜傳」。保留印文，中末疑倒 |
| 实表 | 丁卯[61](https://upload.wikimedia.org/wikipedia/commons/7/73/NLC416-12jh005312-44906_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=61)／[48](https://upload.wikimedia.org/wikipedia/commons/6/63/NLC416-12jh003129-43598_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=48)，己卯[64](https://upload.wikimedia.org/wikipedia/commons/7/73/NLC416-12jh005312-44906_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=64)／[51](https://upload.wikimedia.org/wikipedia/commons/6/63/NLC416-12jh003129-43598_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=51)，辛卯[67](https://upload.wikimedia.org/wikipedia/commons/7/73/NLC416-12jh005312-44906_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=67)／[55](https://upload.wikimedia.org/wikipedia/commons/6/63/NLC416-12jh003129-43598_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=55) | 两本逐日皆卯子午，名杜传。丁己干上未，辛干上戌，均从支卯起 |

[五版59提要](https://upload.wikimedia.org/wikipedia/commons/7/73/NLC416-12jh005312-44906_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=59)合计六十。六癸丑戌未为不虞。无克阳日甲丙戊庚各六为自任。丁己辛各逢丑巳未共九为自信。六乙、六壬、丁己辛各逢酉亥，初自刑合十八。再计三卯才足杜传二十一。这个数能佐证表的归类，不能确定中末先后。

初自刑时要查初从哪一面来。乙丑伏吟虽是阴日，一课为乙贼辰，初从干课来，改取支上丑为中，丑刑戌，故辰丑戌。壬辰初亥自刑，换支上辰，辰再自刑，末才用辰冲戌。把「顛倒日辰」直接读作取冲会在中传就出错。

## 找到真正能分清两说的格

从其他548格以外的172格检验。算法只输入按日局还原的四课与位移，逐格求传后才读两本表。替代读法只换一个条件。以下列影响范围，数据逐条列基准及改法所得。

| 条件 | 检验范围 | 结果 |
|---|---|---|
| [八专](https://upload.wikimedia.org/wikipedia/commons/7/73/NLC416-12jh005312-44906_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=51)与遥克先后 | 非返吟八专16 | 若先走遥克，甲寅四、九，己未三、十一，庚申二、八、十共7格变动。余9格无法检验这项先后 |
| [别责](https://upload.wikimedia.org/wikipedia/commons/7/73/NLC416-12jh005312-44906_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=49)柔日 | 三刚六柔 | 阴日取支前四位本支。再取其上神会改动全部六柔日。辛未四，干上未，未前三合取亥，得亥未未。再取亥上申则成申未未 |
| [遥克](https://upload.wikimedia.org/wikipedia/commons/7/73/NLC416-12jh005312-44906_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=46) | 嚆矢40、弹射25 | 二三四课上神去重后，22课双向都有克。先选方向后，仍有两候选的11课中，8嚆矢、3弹射。两组有交集 |
| 昴星 | 虎视4、冬蛇掩目12 | 刚取酉上，后接支上干上。柔取酉下，后接干上支上 |
| 伏吟60 | 六乙六癸有克，48无克 | 撤三卯特例或照总按改序，各只动同三格，所动传位不同 |
| 无亲6 | 井栏射4、八专2 | 辛未巳丑辰，丁丑己丑亥未丑，辛丑亥未辰，丁未己未巳丑丑 |

己未十一四课为酉己、亥酉、酉未、亥酉。同位无直接贼克，第四课上亥逆数亥戌酉，中末干上，故酉酉酉，题八专独足。若先取己克亥，则成亥丑卯。[五版75](https://upload.wikimedia.org/wikipedia/commons/7/73/NLC416-12jh005312-44906_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=75)及[短本62](https://upload.wikimedia.org/wikipedia/commons/6/63/NLC416-12jh003129-43598_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=62)都能鉴别。

壬辰十为寅壬、巳寅、未辰、戌未。壬克巳，未戌又都克壬。先取克壬之神，再因戌与壬同阳而取戌，得戌丑辰。两土同五行，此例能排除只凭两候选五行去选。[五版67](https://upload.wikimedia.org/wikipedia/commons/7/73/NLC416-12jh005312-44906_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=67)及[短本55](https://upload.wikimedia.org/wikipedia/commons/6/63/NLC416-12jh003129-43598_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=55)。不可直接移用于涉害条的「比」。

## 返吟交叉检查

有克54格已计入前条548。短本无依下分始入2、重审28、元首2、比用16、涉害4、缀瑕2。先依前文定初，取初冲、再取中冲，54格均首尾同。庚戌七取寅申寅，末一步[短本42](https://upload.wikimedia.org/wikipedia/commons/6/63/NLC416-12jh003129-43598_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=42)作申刑寅，[五版54](https://upload.wikimedia.org/wikipedia/commons/7/73/NLC416-12jh005312-44906_%E5%A4%A7%E5%85%AD%E5%A3%AC%E6%8E%A2%E5%8E%9F.pdf#page=54)作申衝寅。申既刑寅又冲寅，单看结果无法判断用了哪种关系。若把刑推广到全部无依，例如戊辰七亥巳亥，巳刑申，便不能回到亥。

## 复查与续接

运行 `python study/research/tanyuan-special-2848-r1.py` 和 `python -m unittest discover -s tests -p 'test_tanyuan_special_2848.py'`。WIT-6559–6575。新增172格两表三传和上述分名均合。合前条短本720格三传全合，五版718格合，仍保留丁酉九与甲辰十两处异文。此为已知一书两表后的规则复原，不能证明传法独有、他书一律如此或占验有效。研究脚本与产品隔离。

下接《六壬粹言》辨非、立课、附按及三传图，分核「擇比」、题数与逐格，另追同文来源。
