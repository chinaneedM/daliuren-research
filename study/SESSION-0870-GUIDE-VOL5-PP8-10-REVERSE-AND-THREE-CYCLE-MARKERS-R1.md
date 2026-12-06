# SESSION-0870-GUIDE-VOL5-PP8-10-REVERSE-AND-THREE-CYCLE-MARKERS-R1

2026-12-06。恢复HEAD f072bebd0cd837dbcf5b1a60d67957b2917ce575，tree 130d19fba0744ba0ef87285af6c70eeb4b694c9b（40位，与Git commit API及回执一致）。精确CI 47637948868及47637940069均completed success；实际核前者五job及foundation回执。递归树1224项、truncated=false，1206工作路径全部存在，回执14绑定无差异，188 OPEN、P0 0001，PR0。上一轮38位tree异常本轮不再出现，原因尚未确定；未声称重跑全仓或修复Git服务。

## 实际来源

[1925文明书局主本](https://upload.wikimedia.org/wikipedia/commons/9/9b/NLC416-12jh005348-45347_%E5%85%AD%E5%A3%AC%E6%8C%87%E5%8D%97.pdf)，248页，实际截图卷五印8–11（零基231–234）。[法海录文](https://www.qiwentop.com/yizang/shu-shu/liu-ren-zhi-nan-zhu-jie/6/) l338–486；知命31直接打开失败，未记为已读。[太乙书局录文](https://book.taiyi.me/卜/注解大六壬指南/注解大六壬指南(卷四)) l436–545、549–661定向查看表格、岁季煞；底本未核，不作独立原刻。搜索摘要另有精校本，仅线索，不升证。未取得新高清原图或重算整本哈希。

## 印8复核与印9逆行

印8原印戌组标题天书、正文天书，法海l360标题天害。亥组天诏并二马受恩，法海l366二鸾；丑组天牛加六奇怪病，法海l398牛病。三处以本版原印为主，保留录文差异，非断语真伪裁定。核毕原页及首三逆行组，p8完整。印9从寅逆行至戌逆行：寅风煞、卯烛命、辰厌对与血光、巳月害和阴煞/空竹等、午破器化神地咒、未阴奸邪神床煞、申绕猴风解（正文天猴及风伯、天解）、酉轩辕天鸡、戌天狗四足月厌石光。结合录文l414–453，保留占类、天将、所临/发用、克日/辰条件，月厌与月害不同；传统病占或怪异之说不作现实诊疗/灾害判断。印9页末月驿段明确正五九申、二六十巳、三七冬寅、四八腊亥；录文月序l449有错排，不能凭录文反填。月驿在初中末传的迟速及天将决定吉凶是传统条件，不能从马星独断结果。

## 印10三轮结构

原图按四月一轮、每轮逆三支，依序十二组（包括印9首组）：
["申巳寅亥","酉午卯子","戌未辰丑","亥申巳寅","子酉午卯","丑戌未辰","寅亥申巳","卯子酉午","辰丑戌未","巳寅亥申","午卯子酉","未辰丑戌"]。
酉组鬼吏长绳天咒；戌组光影黄幡火怪；亥组狱门酒网女雷劫；子组坎魈灾煞镜披麻；丑组五盗小天迷惑月；寅组天盗雷公下；卯组桃池悬索大时；辰组邪鬼；巳组月德亡神游祸；午组大煞、午正、伏骨；未组下丧、月鬼、秽、丧魂。原图末组丧魂等组合与天将、年命、日辰、发用关联，印10全文路径已读，部分细字如坎魈标题、下丧末组待进一步辨核，暂不计完整；印11仅衔接定位。不能用同位多名重复计证。

## 独立JS检验

月序m=0..11，子0序。月驿(申-3m)mod12，与以月建取三合驿马完全一致；天猴(申-m)mod12，相等条件2m≡0 mod12，因此仅正七月同位。三轮十二组每组相差一个起点，组内四值循环三遍，与逆十二不同。印10月德支巳寅亥申，恰为上表月德干丙甲壬庚的寄宫映射；这是结构解释候选，不是原书明确说明或许可混同干、支字段。独立复算：
```json
{
  "horse_vs_three_harmony": 12,
  "horse_monkey_equal_months": [
    1,
    7
  ],
  "observed_12_groups_x_4_cells": 48,
  "group_repeat_12_months": 144,
  "monthly_group_permutation": 12,
  "month_virtue_branch_lodging_matches": 12,
  "horse_monkey_different_months": 10
}
```
逐月参照：
```json
[
  {
    "month": 1,
    "build": "寅",
    "horse": "申",
    "monkey": "申",
    "month_virtue_branch": "巳",
    "month_virtue_stem": "丙"
  },
  {
    "month": 2,
    "build": "卯",
    "horse": "巳",
    "monkey": "未",
    "month_virtue_branch": "寅",
    "month_virtue_stem": "甲"
  },
  {
    "month": 3,
    "build": "辰",
    "horse": "寅",
    "monkey": "午",
    "month_virtue_branch": "亥",
    "month_virtue_stem": "壬"
  },
  {
    "month": 4,
    "build": "巳",
    "horse": "亥",
    "monkey": "巳",
    "month_virtue_branch": "申",
    "month_virtue_stem": "庚"
  },
  {
    "month": 5,
    "build": "午",
    "horse": "申",
    "monkey": "辰",
    "month_virtue_branch": "巳",
    "month_virtue_stem": "丙"
  },
  {
    "month": 6,
    "build": "未",
    "horse": "巳",
    "monkey": "卯",
    "month_virtue_branch": "寅",
    "month_virtue_stem": "甲"
  },
  {
    "month": 7,
    "build": "申",
    "horse": "寅",
    "monkey": "寅",
    "month_virtue_branch": "亥",
    "month_virtue_stem": "壬"
  },
  {
    "month": 8,
    "build": "酉",
    "horse": "亥",
    "monkey": "丑",
    "month_virtue_branch": "申",
    "month_virtue_stem": "庚"
  },
  {
    "month": 9,
    "build": "戌",
    "horse": "申",
    "monkey": "子",
    "month_virtue_branch": "巳",
    "month_virtue_stem": "丙"
  },
  {
    "month": 10,
    "build": "亥",
    "horse": "巳",
    "monkey": "亥",
    "month_virtue_branch": "寅",
    "month_virtue_stem": "甲"
  },
  {
    "month": 11,
    "build": "子",
    "horse": "寅",
    "monkey": "戌",
    "month_virtue_branch": "亥",
    "month_virtue_stem": "壬"
  },
  {
    "month": 12,
    "build": "丑",
    "horse": "亥",
    "monkey": "酉",
    "month_virtue_branch": "申",
    "month_virtue_stem": "庚"
  }
]
```

## 边界

印8、9新增完整，p5–9共5/22（非卷首连续）；p1–4、10部分，p11定位；前四卷212页，历史合217/234。新增1999–2001访问见证非独立版本；188 OPEN/1 CLOSED，无新独立效验，软件冻结。NEXT0871：核p10余细字，顺读p11–12三轮及成神、天马等循环，保留p1–4密格及圆图整体规则未决，不因局部困难阻断正文。
