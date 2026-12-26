"""Count bounded title lists; neither reconstructs lost texts nor authenticates editions."""
K = '克贼 比用 涉害 遥克 昴星 八专 别责 伏吟 返吟 三光 三阳 三奇 六仪 时泰 龙德 官爵 富贵 轩盖 铸印 斫轮 引从 亨通 繁昌 荣华 合欢 和美 德庆 盘珠 连珠 顺连茹三奇十二课 逆连茹三奇十二课 玄胎 励德 龙战 游子 六纯 赘婿 乱首 淫浃 芜淫 斩关 闭口 刑德 孤寡 三交 三阴 九丑 度厄 无禄绝嗣 天网 天狱 天祸 天寇 死奇 解离 刑伤 侵害 殃咎 冲破 鬼墓 魄化 灾厄 逵福 间传 全局 二烦'.split()
D = '元首 重审 知一 涉害 遥克 昴宿 别责 八专 伏吟 返吟 三光 三阳 三奇 六仪 时太 龙德 官爵 富贵 轩盖 铸印 斫轮 引从 亨通 繁昌 荣华 德庆 合欢 和美 斩关 闭口 游子 三交 乱首 赘壻 冲破 淫佚 旡淫 解离 孤寡 度厄 无禄 绝嗣 迍福 侵害 刑伤 二烦 天祸 天狱 天寇 天网 魄化 三阴 龙战 死奇 灾厄 殃咎 九丑 鬼墓 励德 盘珠 全局 玄胎 连珠 间传 六纯 十杂 物类'.split()
Z = '元首 重审 知一 涉害 遥克 昴星 别责 八专 伏吟 返吟 三光 三阳 三奇 六仪 时泰 官爵 富贵 龙德 轩盖 铸印 斫轮 引从 亨通 繁昌 荣华 德庆 合欢 和美 斩关 闭口 游子 三交 乱首 赘婿 冲破 淫佚 芜淫 孤寡 度厄 无禄绝嗣 迍福 侵害 刑伤 二烦 天祸 天狱 天寇 天网 魄化 三阴 龙战 死奇 灾厄 殃咎 九丑 鬼墓 励德 盘珠 全局 玄胎 连珠 间传 六纯 杂状'.split()
COARSE = {'元首':'克贼','重审':'克贼','知一':'比用','无禄':'无禄绝嗣','绝嗣':'无禄绝嗣','赘壻':'赘婿'}
PROBE = {'昴宿':'昴星','时太':'时泰','淫佚':'淫浃','旡淫':'芜淫','迍福':'逵福'}
def compare(a,b,m):
    s={m.get(x,x) for x in a};t={m.get(x,x) for x in b}
    return len(s),len(t),len(s&t),sorted(s-t),sorted(t-s)
assert [len(K),len(D),len(Z)]==[66,67,64]
assert all(len(x)==len(set(x)) for x in (K,D,Z))
assert compare(K,D,{})[:3]==(66,67,54)
assert compare(K,Z,{})[:3]==(66,64,58)
assert compare(K,D,COARSE)[:3]==(66,65,58)
assert compare(K,Z,COARSE)[:3]==(66,63,60)
assert compare(K,D,COARSE|PROBE)[:3]==(66,65,63)
assert compare(K,Z,COARSE|PROBE)[:3]==(66,63,62)
assert compare(K+['物类'],D,COARSE)[:3]==(67,65,59)
assert compare(K+['物类'],Z,COARSE)[:3]==(67,63,60)
for name,s in [('Daquan',D),('Zhizhi',Z)]:
    for stage,m in [('literal',{}),('coarse',COARSE),('unproved-variant-probe',COARSE|PROBE)]:
        print(name,stage,compare(K,s,m))
print('PASS: 66 directory rows; 67/64 reference labels; hierarchy and variant scenarios separated')
