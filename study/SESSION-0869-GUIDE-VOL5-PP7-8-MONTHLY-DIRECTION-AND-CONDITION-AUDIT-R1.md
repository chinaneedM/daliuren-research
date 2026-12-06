# SESSION-0869-GUIDE-VOL5-PP7-8-MONTHLY-DIRECTION-AND-CONDITION-AUDIT-R1

2026-12-06。基线HEAD 0e682d8c9f1d36249e0fc0c059b16457e5620045，0868 CI 47637210033 completed success，五job及回执步骤成功。R2回执与Git commit API均给38位tree标识a3f85c798dbd6f3f4d2e2e721a1cf59e6af055，create_tree 422。按HEAD读取递归树1223项、truncated=false、1205工作路径均存在；6个权威blob匹配回执。改用临时分支分步提交后校验差异、无损快进main，未声称异常tree标识已修复或本地全仓重跑。

## 原页与边界

实际web截图[1925主本](https://upload.wikimedia.org/wikipedia/commons/9/9b/NLC416-12jh005348-45347_%E5%85%AD%E5%A3%AC%E6%8C%87%E5%8D%97.pdf)印6–9，零基229–232，248页。[知命30](https://shuyuan.zhiming.life/read/%E5%85%AD%E5%A3%AC%E6%8C%87%E5%8D%97%E6%B3%A8%E8%A7%A3/30) l226–353及[31](https://shuyuan.zhiming.life/read/%E5%85%AD%E5%A3%AC%E6%8C%87%E5%8D%97%E6%B3%A8%E8%A7%A3/31) l5–79、213–250。p6喝散秋冬亥寅，录文寅亥；天转地转完整干支复见。p7完整；p8读全页路径但个别细字待核；p9定位。未取得高清局部、未重算整本哈希；合编现代1998天气例不属此主本。

## 研习

月序m=0..11、支序子至亥、正月起点a，顺为(a+m) mod12，逆为(a-m) mod12。此处输出为神煞所属支，非天地盘位移。印7四废丧车收束，月建寅起至申起共七组：月建、小时与蛇龙组合；卯组天龙名禄、游煞出行、蛇草；辰组天医/巫/瘟分对象；巳组火烛同蛇雀并克日/辰分身宅，死神虎条件；午组死气、官符、孝服、谩语并空、花煞并朱；未组井煞虎魁害、大小耗开库求财及入宅加墓发用、天印；申组月破破坏与解冤忧、易产、婚娶忌不一律凶，兵/路/阳年缠绕分用。p8承路神阳年，顺行酉书信与朱、门贵，天机/钱象；戌原印天书、录文口诀天害而释天书，愿/地医分用；亥飞魂临年命日辰发用、伏殃、天诏并二马/二鸾疑字、病煞墓虎、儿煞；子生气后合/龙与雨煞旺相；丑血支、天坑、佛煞、天牛六奇等细字未闭合、坟墓加宅；逆行亥神煞/天猪六丁/月合、子天鼠/天视、丑天怪。其余逆行及三合例p9定位。以上为原书传统断语分条件整理，不为疾病或灾害现实预测。相同支值不等于独立证据；同位不自动互换术名。

## 独立计算

12个月正逆各12起点，验证两方向内部各为置换；月建月破、生气死气对冲、月合=月建六合、月害=月建六害。两方向起点相遇须2m ≡ c-a (mod12)，72对同奇偶起点各相遇2月，144个组月实例；不是预测统计，不声称未读逆行正文已研习。

```json
{
  "domain_months": 12,
  "monthly_forward_permutation": 12,
  "monthly_reverse_permutation": 12,
  "month_break_opposition": 12,
  "life_death_opposition": 12,
  "month_union_six_union": 12,
  "month_harm_six_harm": 12,
  "cross_direction_same_month_pairs": 144,
  "cross_direction_distinct_pairs_ever_equal": 72
}
```
```json
[
  {
    "month": 1,
    "month_build": "寅",
    "month_break": "申",
    "month_union": "亥",
    "month_harm": "巳",
    "life": "子",
    "death": "午",
    "heaven_doctor": "辰"
  },
  {
    "month": 2,
    "month_build": "卯",
    "month_break": "酉",
    "month_union": "戌",
    "month_harm": "辰",
    "life": "丑",
    "death": "未",
    "heaven_doctor": "巳"
  },
  {
    "month": 3,
    "month_build": "辰",
    "month_break": "戌",
    "month_union": "酉",
    "month_harm": "卯",
    "life": "寅",
    "death": "申",
    "heaven_doctor": "午"
  },
  {
    "month": 4,
    "month_build": "巳",
    "month_break": "亥",
    "month_union": "申",
    "month_harm": "寅",
    "life": "卯",
    "death": "酉",
    "heaven_doctor": "未"
  },
  {
    "month": 5,
    "month_build": "午",
    "month_break": "子",
    "month_union": "未",
    "month_harm": "丑",
    "life": "辰",
    "death": "戌",
    "heaven_doctor": "申"
  },
  {
    "month": 6,
    "month_build": "未",
    "month_break": "丑",
    "month_union": "午",
    "month_harm": "子",
    "life": "巳",
    "death": "亥",
    "heaven_doctor": "酉"
  },
  {
    "month": 7,
    "month_build": "申",
    "month_break": "寅",
    "month_union": "巳",
    "month_harm": "亥",
    "life": "午",
    "death": "子",
    "heaven_doctor": "戌"
  },
  {
    "month": 8,
    "month_build": "酉",
    "month_break": "卯",
    "month_union": "辰",
    "month_harm": "戌",
    "life": "未",
    "death": "丑",
    "heaven_doctor": "亥"
  },
  {
    "month": 9,
    "month_build": "戌",
    "month_break": "辰",
    "month_union": "卯",
    "month_harm": "酉",
    "life": "申",
    "death": "寅",
    "heaven_doctor": "子"
  },
  {
    "month": 10,
    "month_build": "亥",
    "month_break": "巳",
    "month_union": "寅",
    "month_harm": "申",
    "life": "酉",
    "death": "卯",
    "heaven_doctor": "丑"
  },
  {
    "month": 11,
    "month_build": "子",
    "month_break": "午",
    "month_union": "丑",
    "month_harm": "未",
    "life": "戌",
    "death": "辰",
    "heaven_doctor": "寅"
  },
  {
    "month": 12,
    "month_build": "丑",
    "month_break": "未",
    "month_union": "子",
    "month_harm": "午",
    "life": "亥",
    "death": "巳",
    "heaven_doctor": "卯"
  }
]
```

## 进度

新增印7完整，p5–7共3/22非连续于卷首；p1–4、8部分，p9定位，历史合215/234。新增1996–1998同源见证，188 OPEN/1 CLOSED，软件冻结，无新独立效验。NEXT0870：核p8细字，继续p9逆行余组及三合月驿、p10；p1–4密表与全转图、日墓进退神保留未决。
