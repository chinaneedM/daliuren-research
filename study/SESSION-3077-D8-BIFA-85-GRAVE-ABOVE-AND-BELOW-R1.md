# SESSION-3077　俯丘仰仇，仰看本宫上神还是天将

2027-01-01 · D8 · [上篇](SESSION-3076-D8-BIFA-84-WATER-MAO-DOMAIN-R1.md) · [复算](research/qiu-chou-3077-r1.py) · [六表明细](data/qiu-chou-3077-r1.json) · [测试](../tests/test_qiu_3077.py)

**乙巳原解明确看酉本宫上的巳；乙未照此看却不受克，改看夜将白虎才合。** 甲子夜例两种解释都能通过，单看它不能决定“仰”的对象。

[四库系卷十 43b](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L775-L778)、[通行卷十二](https://zh.wikisource.org/zh-hans/六壬大全/12)及[《集成》480 册页 66](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/66)所列俯丘仰仇，甲子明确夜，乙未句尾也有夜。乙巳是否同受“夜”管辖，以下保留两种配置。邱、丘及仇、讎、讐按原载体保留，本文标题从简。

## 固定初传再向三个方向查看

初传 p，位移 k。所坐地盘是 p−k，本宫上神是 p+k，天将则按[2155](SESSION-2155-XINGLI-XIEJI-NOBLE-THREE-PROFILES-AND-DAYLIGHT-BOUNDARY-R1.md) A 表起贵。先查坐位是不是 p 本身五行的墓，再各查本宫上神、初乘昼将、初乘夜将是否克 p。三种上方关系分别保存。

| 实看图页与日局 | 初坐 | 本宫上神 | 昼、夜初将 | 受克来源 |
|---|---|---|---|---|
| [481 册页 47，甲子六局](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/47) | 寅坐未 | 酉 | 天后、白虎 | 本宫与夜将 |
| [482 册页 33，乙巳五局](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_482_(1700-1725).djvu/33) | 酉坐丑 | 巳 | 玄武、螣蛇 | 本宫与夜将 |
| [482 册页 5，乙未五局](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_482_(1700-1725).djvu/5) | 卯坐未 | 亥 | 六合、白虎 | 仅夜将 |
| [481 册页 108，丙戌五局](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/108) | 酉坐丑 | 巳 | 太阴、贵人 | 仅本宫 |

- 甲子图题即有俯丘仰讎，昼后夜虎。寅木与日干甲同属木，未兼两者之墓。六表初中同寅酉，T 末申、其余末辰，不影响本项。
- 乙巳图解直指酉之本宫受巳克并称俯丘仰仇，这是本宫说最直接的证据。旁文又谈昼贵临身。丑为金墓，日干乙木之墓却是未，故不能把丘一律指日墓。补[1844](SESSION-1844-YISI-D8-D4-D1-REMOTE-AND-GROUP-ORDER-R1.md)原图。
- 乙未图确认卯加未、昼合夜虎。亥水生卯，不能称本宫来克。原图未见此处明题俯丘仰仇，第八十五法的夜字与将克说相容。补[1764](SESSION-1764-YIWEI-D8-D4-WOOD-GROUP-AND-REFERENCE-R1.md)。
- 丙戌不是本段列例。与乙巳同局、同初、同传，昼夜都没有初将克酉，图解仍明举丑墓巳克，夜将又按土助财论。不能把这盘反过来登记为明题俯丘仰仇。

## 全表反查与反向词序

在[3064 六表](SESSION-3064-D8-SIX-TABLES-AND-THREE-PUNISHMENT-ORDER-R1.md)各自三支可读范围，五行顺行、土从申起，初坐本墓 K/T/D/F/S/Y 依次 45、40、44、42、51、51 键。再加本宫上神克初，六表各恰三键，甲子六、乙巳五、丙戌五。加夜将克初则各 11、11、11、11、14、14 键，均包含三个正文例，不能据全中便断这就是排他定义。三例均无地盘克初，故它们也不符合本法开头的上下夹克。

[卷七八迍订讹](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_007.txt#L393-L402)说未临寅，木墓未，土畏木，恰为仰丘俯仇。癸酉八局未子巳，初未坐寅，寅木克未土而木墓正是未；F 初字缺，留缺。另[天狱订讹](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_007.txt#L770-L779)又引三丘。不能只凭出现“丘仇”二字就颠倒上下照搬。原例不同、参照不同，不做词义唯一化。

执行 `python study/research/qiu-chou-3077-r1.py`。本轮定向图证待全库去重，未新增正式来源。下篇转夹克与内战的版本差异。
