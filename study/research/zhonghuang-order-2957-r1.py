"""Compare explicitly collated section starts, never the dealt order of generals."""
DAQUAN = '贵蛇雀合勾龙空虎常玄阴后'
NLC_VERSE = ('蛇雀合','勾龙后阴玄常虎空贵')  # A01459, images 7, 8
NLC_GLOSS = {
    45:'蛇',46:'雀',47:'合勾',48:'龙后',49:'阴玄',50:'常虎',51:'空贵'
}
JICHENG = '蛇雀合勾龙空虎常玄阴后'  # two names only; no distinct noble paragraph
NAMES_ONLY = '空常'
# Editorial list order has no guarantee of being the order on the lost leaves.
REPORT = {'官讼':'贵常空虎玄阴后','来意':'龙蛇雀合勾'}


def starts(parts):
    return ''.join(parts[k] for k in sorted(parts))


def rotations(order):
    return {order[k:]+order[:k] for k in range(len(order))}


def matches(order, groups):
    """Every cut giving the same two sets in either sequence; count each cut once."""
    symbols = ''.join(groups.values())
    if len(set(symbols))!=len(symbols) or len(set(order))!=len(order) or set(order)!=set(symbols):
        raise ValueError('need two disjoint groups partitioning a complete order')
    if len(groups)!=2:
        raise ValueError('two groups required')
    answer = []
    for n in range(1,len(order)):
        for key,group in groups.items():
            if set(order[:n])==set(group):
                answer.append((n,key))
    return answer


def circular_blocks(order, group):
    if not group or len(set(group))!=len(group) or not set(group)<=set(order):
        raise ValueError('invalid group')
    return [n+1 for n in range(len(order))
            if set((order*2)[n:n+len(group)])==set(group)]


if __name__=='__main__':
    order = starts(NLC_GLOSS)
    print('国图正文、释义', ''.join(NLC_VERSE),order)
    print('任意起点取一方向可得',order in rotations(DAQUAN)|rotations(DAQUAN[::-1]))
    print('线性切口',[(s,matches(s,REPORT)) for s in [order,DAQUAN]])
    print('大全环取',[(k,circular_blocks(DAQUAN,v)) for k,v in REPORT.items()])
    print('集成只见名',NAMES_ONLY,'未见独段',set(DAQUAN)-set(JICHENG))
