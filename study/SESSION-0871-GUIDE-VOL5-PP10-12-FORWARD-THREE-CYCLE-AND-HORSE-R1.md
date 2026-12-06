# SESSION-0871-GUIDE-VOL5-PP10-12-FORWARD-THREE-CYCLE-AND-HORSE-R1

2026-12-06。恢复HEAD de1223f00fc35f6bba72bc01924bef014c929f5a，tree 99265b8caf32aeb19200c9bf2912eddcca6f3042；精确CI run 47638563391 五job成功，实际foundation回执14绑定和递归树1225项、1207工作路径、188开放问题身份、P0一致。PR0。未在本地重跑全仓。

## 原页及校勘

实际打开[1925文明书局本](https://upload.wikimedia.org/wikipedia/commons/9/9b/NLC416-12jh005348-45347_%E5%85%AD%E5%A3%AC%E6%8C%87%E5%8D%97.pdf)248页，截图卷五印10–12（零基233–235），[法海录文](https://www.qiwentop.com/yizang/shu-shu/liu-ren-zhi-nan-zhu-jie/6/)l447–581实际读；同源访问非独立早刻。印10坎魈标题及坑坎/山魈正文、末列丧魄清晰，前向勘误0870的丧魂（历史不改）。原文丧魄卦有临年命、日辰、发用及乘虎等限定，不能把一个同位神煞单独判凶。印10其余十组结合0870全文复核，天狱并朱勾、雷公随将、悬索见鬼、月德、亡神、伏骨均区分条件。印10补核完整。

印11顺三支循环，起巳成神组，后十一组起午至辰；前十一组在p11，末辰组在p12。成神需旺相生合，天旺用于迁进，天破病占反作吉义；天信信息、反激仇报、阳煞口舌、天火同蛇雀、雨师旺相、产煞后阴/勾虎等均为书载占类条件，不是现实医疗/天气证据。天厕原印目读尊长异录文尊果。p11全文完整。p12首列天械/上丧及顺行总结；天马从午起顺阳支每月加二，皇恩从未起顺阴支每月加二（均六月循环）。天财辰、天刑寅、怪煞卯、兽煞戌按相同六位规则。注意皇恩的六位圆图组与前方表十二值不同，不以同名强并；天马与月驿并非同一个标记。圣心正月亥，单月进一支，双月取同对月之冲，玉宇/玉字、金堂同法但不同起点。原印金堂正文目读日德，与录文月德相异；玉宇/玉字及天马朝廷信字细形待进一步核查，p12暂部分。p1–4密格及转图全规则未解决。

## 独立JS枚举（结构非效验）

以子0序、月序m=0..11。月驿H=8−3m，成神C=5+3m，均mod12；H+C≡1，因此按六合映射必同位配对而非独立证据。顺三轮各组首位相邻，每月12组为置换。天马T=6+2m，皇恩E=7+2m；T=H等价5m≡2 mod12，仅m=10即十一月；圣心S=11+floor(m/2)+6(m mod2)。皇恩方表使用前轮记录的12值作对照，不裁同名古义。

```json
{
  "checks": {
    "forward4cells": 48,
    "forwardPermutation": 12,
    "horseChengLiuhe": 12,
    "horseTianmaEqual": [
      11
    ],
    "tianmaPeriod6": true,
    "huangPeriod6": true,
    "huangVsTable": [],
    "heartMatches": 12
  },
  "months": [
    {
      "month": 1,
      "horse": "申",
      "cheng": "巳",
      "tianma": "午",
      "huang": "未",
      "heart": "亥"
    },
    {
      "month": 2,
      "horse": "巳",
      "cheng": "申",
      "tianma": "申",
      "huang": "酉",
      "heart": "巳"
    },
    {
      "month": 3,
      "horse": "寅",
      "cheng": "亥",
      "tianma": "戌",
      "huang": "亥",
      "heart": "子"
    },
    {
      "month": 4,
      "horse": "亥",
      "cheng": "寅",
      "tianma": "子",
      "huang": "丑",
      "heart": "午"
    },
    {
      "month": 5,
      "horse": "申",
      "cheng": "巳",
      "tianma": "寅",
      "huang": "卯",
      "heart": "丑"
    },
    {
      "month": 6,
      "horse": "巳",
      "cheng": "申",
      "tianma": "辰",
      "huang": "巳",
      "heart": "未"
    },
    {
      "month": 7,
      "horse": "寅",
      "cheng": "亥",
      "tianma": "午",
      "huang": "未",
      "heart": "寅"
    },
    {
      "month": 8,
      "horse": "亥",
      "cheng": "寅",
      "tianma": "申",
      "huang": "酉",
      "heart": "申"
    },
    {
      "month": 9,
      "horse": "申",
      "cheng": "巳",
      "tianma": "戌",
      "huang": "亥",
      "heart": "卯"
    },
    {
      "month": 10,
      "horse": "巳",
      "cheng": "申",
      "tianma": "子",
      "huang": "丑",
      "heart": "酉"
    },
    {
      "month": 11,
      "horse": "寅",
      "cheng": "亥",
      "tianma": "寅",
      "huang": "卯",
      "heart": "辰"
    },
    {
      "month": 12,
      "horse": "亥",
      "cheng": "寅",
      "tianma": "辰",
      "huang": "巳",
      "heart": "戌"
    }
  ]
}
```

## 边界及NEXT

p10–11新增完整，卷五p5–11=7/22（非卷首连续），p1–4/12部分；历史219/234编号页。新增DLR-WIT-2002–2003，不增加独立版本或效验。188 OPEN/1 CLOSED，生产冻结。SESSION-0872 复核p12玉宇/玉字、金堂日德/月德与天马皇恩文字及同名异起，顺读p13–14圣心后续、天月德及季月细则。卷五p5–11完整7/22（非卷首连续）、p1–4/12部分，历史219/234；188 OPEN/1 CLOSED，软件冻结，不计效验。
