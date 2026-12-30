# SESSION-2953　为什么辛丑斫轮能查课位，却难定辛的寄宫

2026-12-30 · D8 · [前查日表](SESSION-2876-D8-WHEEL-THIRD-LESSON-AND-PO-R1.md) · [九个可区分日局](SESSION-2892-D8-XIN-SEAT-DISCRIMINATING-TRANSMISSIONS-R1.md) · [卷十八异字](SESSION-2952-D8-GUANYUE-REPEATED-LEAVES-R1.md) · [复算](research/xinchou-wheel-2953-r1.py) · [测试](../tests/test_xinchou_wheel_2953.py)

把辛轮流假放在十二宫，**第三课上神始终为申，第四课上神始终为卯**。只用直接贼克、去重和比用，十一种假放能推出同一组三传。这个例子的辨别力取决于书中另写了哪些条件。

## 一　先分清哪一本文字提出了问题

北大 CADAL02033457 标（十八），[图2](https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3d/CADAL02033457_講武全書兵占（十八）.djvu/page2-1280px-CADAL02033457_講武全書兵占（十八）.djvu.jpg)内题卷十九《大六壬开云观月经下》，六仪第一。[图7](https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3d/CADAL02033457_講武全書兵占（十八）.djvu/page7-1280px-CADAL02033457_講武全書兵占（十八）.djvu.jpg)斫轮第四，夹说以庚辛申酉为斧斤，太冲加临发用，例题辛丑正月辰时，太冲传送上。[图8](https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3d/CADAL02033457_講武全書兵占（十八）.djvu/page8-1280px-CADAL02033457_講武全書兵占（十八）.djvu.jpg)另说吉将和金木空亡，止于铸印第五前。歌中申字中部较显，参[国图卷十九图5](https://thumb.wikimedia.org/wikipedia/commons/thumb/5/51/NLC892-411999023646-41121_講武全書兵占_第27冊.pdf/page5-1280px-NLC892-411999023646-41121_講武全書兵占_第27冊.pdf.jpg)申酉庚辛、发用得其情，不强补北大淡笔。下文“不”后石旁字仍待核。

本段未见亥将明题，亦未见第三课、尉山人或九日表。与国图、日藏写本 WIT6920–6921 分载。明题亥将及两组九日另见《大全》注。复看[天津七册图12](https://thumb.wikimedia.org/wikipedia/commons/thumb/6/62/NLC892-GBZX0301010256-249526_大六壬大全_十三卷_第7冊.pdf/page12-500px-NLC892-GBZX0301010256-249526_大六壬大全_十三卷_第7冊.pdf.jpg)、[集成480图94](https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1c/Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/page94-1920px-Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu.jpg)首组第五己丑，次组第八己酉。[四库卷六图33](https://thumb.wikimedia.org/wikipedia/commons/thumb/8/84/CADAL06054172_六壬大全·卷六.djvu/page33-500px-CADAL06054172_六壬大全·卷六.djvu.jpg)首组第五亦作己酉，夹注九日下有第三课，卯巳之间呈戊形，内横不清。[四库录文](https://zh.wikisource.org/zh-hant/六壬大全_(四庫全書本)/卷06) L207作戊，[另一录文](https://zh.wikisource.org/zh-hant/六壬大全/8) L408作戌。计算用戌属于据位移推出的地支，不能拿来判定影本是否写了内横。

## 二　哪些条件使解固定

1. 卯加申固定顺移七位，辰时按月将加时反推得亥。反推用的是盘上位置，未据正月一词断换将日。
2. 丑上申，申上卯。第三课丑土生申金，第四课申金贼卯木。这半边仅由日支与位移决定。若把注文“第三课”解作支阳，上神与要求的卯不同。原注九日与前举例的适用范围仍须分别核，不能据此径改三为四。
3. 固定辛阴金，变寄宫，先取下贼上，同一上神去重，多候选仅用比用。下面按下贼所得上神列出，未用总钤答案解并列。卯一旦发用，顺七位两次必得戌、巳。

|假放位置|取用前保留的信息|所得|
|---|---|---|
|子、寅、卯、巳、午、戌、亥|只在第四课得卯|卯戌巳|
|丑|第二、四课皆卯，去重为一|卯戌巳|
|辰、未、申|卯外分别有午、寅、戌，比阴仅余卯|卯戌巳|
|酉|亥、卯同阴|到此不决|

八个位置去重后只有卯，余三个由比用归卯。十一是该组假设下的可解数，不能解释为十一种传承或概率。常用辛寄戌四上巳子申卯，前两课均上克。试寄丑四上申卯申卯，前两课的上克都消失。若古书只给卯加申和所传，以上二者无从分辨。若还记录干上巳，倒退七位立即唯一回到戌。2892和2915所取可区分案例仍更有力。

辛丑甲午旬，辰巳空。按申卯指金木则都不空，末传巳空。把条件换成全传不空，会在本例改变筛选结果。吉将另核，不推本例已经具备全部条件，更不推应验。

## 复查与续接

运行 `python study/research/xinchou-wheel-2953-r1.py`。继续查同书明写干上的辛日、异版八专及第三课语境。第三数字册复核已做，第三件独立实物的关系未定。续查上海目录与四库兵占、天一阁备目。原 NEXT、189 OPEN、P0一项、共同与独立复读位置、第三书和软件冻结均保持。
