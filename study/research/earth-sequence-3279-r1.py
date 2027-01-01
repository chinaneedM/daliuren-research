"""Check named offsets, not modern dates. Separate the earth sequence and the four seasonal tables."""
import json
Z='子丑寅卯辰巳午未申酉戌亥'
LABELS='气胎养生浴带官旺衰病死墓'
# Working transcription. Mark physical context in the article.
DIRECT={'木':'申酉戌亥子丑寅卯辰巳午未','火':'亥子丑寅卯辰巳午未申酉戌',
        '金':'寅卯辰巳午未申酉戌亥子丑','水':'巳午未申酉戌亥子丑寅卯辰'}
EARTH='亥子丑卯辰巳午未申申酉戌'


def seq(start):
    return ''.join(Z[(Z.index(start)+i)%12] for i in range(12))


def audit():
    ordinary={p:seq(row[0])==row for p,row in DIRECT.items()}
    scores={}
    for x in Z:
        scores[x]=[l for l,a,b in zip(LABELS,seq(x),EARTH) if a==b]
    observed={'卷八观月经受气':'巳','卷八十杂生':'申','卷八十杂墓':'辰',
              '卷九拟土绝':'亥','卷九拟土胎':'子','卷九异说胎':'午'}
    # test a single equal-step table per section, treating 绝 as the slot before 胎
    tests={k:Z[(Z.index(z)-LABELS.index(k[-1].replace('绝','气')))%12] for k,z in observed.items()}
    return dict(ordinary=ordinary,earth=dict(zip(LABELS,EARTH)),scores=scores,
                omitted=list(z for z in Z if z not in EARTH),repeated=[z for z in Z if EARTH.count(z)>1],
                evidence=observed,impliedStart=tests)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
