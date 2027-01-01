"""Bifa 86. Five lower-to-upper attacks, with and without successive transmissions."""
from pathlib import Path
import json
import runpy

D=runpy.run_path(str(Path(__file__).with_name('jia-gui-3078-r1.py')))
L=D['L']
S=D['A']['S']
Z=L['Z']
MOVE=L['MOVE']
H=L['Q']['HOMES']
KEYS='癸酉8 己酉8 辛酉8 戊辰8 丁酉8'.split()


def bits(lower,upper):
    return ''.join(str(int(D['C'][D['G'][a]]==D['G'][b])) for a,b in zip(lower,upper))


def card(k,s,home=False):
    delta=int(k[2:])-1
    lower=(H[k[0]] if home else k[0])+k[1]+''.join(MOVE(c,delta) for c in s)
    upper=L['tops'](k)+s
    return dict(lower=lower,upper=upper,mask=bits(lower,upper),
                chain=lower[3:]==s[:2],lessons=L['Q']['analyze'](k)['lessons'])


def audit():
    # Second path, explicit elemental pairs, independent of the table readings.
    e=dict(zip('甲乙丙丁戊己庚辛壬癸子丑寅卯辰巳午未申酉戌亥','木木火火土土金金水水水土木木土火火土金金土水'))
    def attack(a,b):
        return e[a]+e[b] in ('土水','水火','火金','金木','木土')
    chains={}
    candidates={}
    for d in range(12):
        for i in range(12):
            word=''.join(Z[(i+d*j)%12] for j in range(4))
            if all(attack(a,b) for a,b in zip(word,word[1:])):
                chains[word]=d
                for j in range(60):
                    g='甲乙丙丁戊己庚辛壬癸'[j%10]
                    if attack(g,Z[(Z.index('寅辰巳未巳未申戌亥丑'[j%10])+d)%12]) and attack(Z[j%12],Z[(j+d)%12]):
                        k=g+Z[j%12]+str((-d)%12+1)
                        candidates.setdefault(k,[]).append(word[1:])
    out={}
    for name,t in L['X']['tables']().items():
        cards={k:card(k,s) for k,s in t.items() if L['X']['D']['kind'](s)=='三支'}
        triple={k:r['upper'][2:] for k,r in cards.items() if r['mask'][2:]=='111'}
        five={k:triple[k] for k in triple if cards[k]['mask']=='11111'}
        special={k:triple[k] for k in triple if not cards[k]['chain']}
        if {k:s for k,s in five.items() if k not in special}!={k:t[k] for k,v in candidates.items() if t[k] in v}:
            raise ValueError(name)
        out[name]=dict(read=len(cards),triple=triple,special=special,five=five,
                       substitute=[k for k,s in triple.items() if card(k,s,True)['mask']=='11111'],
                       examples={k:cards.get(k,t[k]) for k in KEYS})
    return dict(chains=chains,candidates=candidates,tables=out)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
