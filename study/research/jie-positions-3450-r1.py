from collections import Counter
import json

# Received Zhouyi line texts, punctuation and appended variant notes omitted.
BOOK={"節":["不出戶庭无咎","不出門庭凶","不節若則嗟若无咎","安節亨","甘節吉往有尚","苦節貞凶悔亡"],"大壯":["壯于趾征凶有孚","貞吉","小人用壯君子用罔貞厲羝羊觸藩羸其角","貞吉悔亡藩決不羸壯于大轝之腹","喪羊于易无悔","羝羊觸藩不能退不能遂无攸利艱則吉"],"大畜":["有厲利已","輿說輹","良馬逐利艱貞吉日閑輿衛利有攸往","童牛之告元吉","豶豕之牙吉","何天之衢亨"],"革":["鞏用黃牛之革","已日乃革之征吉无咎","征凶貞厲革言三就有孚","悔亡有孚改命吉","大人虎變未占有孚","君子豹變小人革面征凶居貞吉"]}
QUOTES=[
 ('節',2,'不出門庭凶'),('節',5,'甘節吉'),('大壯',2,'貞吉'),
 ('大壯',2,'小人用壯貞厲羝羊觸藩羸其角'),('大畜',6,'何天之衢亨'),
 ('大畜',2,'輿脱輻'),('大畜',2,'輿說輻'),('革',5,'大人虎變'),('革',6,'小人革面征凶')
]


def sub(needle,line):
    s=iter(line)
    return all(x in s for x in needle)


def audit():
    out={}
    for g,i,q in QUOTES:
        texts=BOOK[g]
        out[q]=dict(book=g,claimed=i,claimed_text=texts[i-1],
            exact=[n for n,x in enumerate(texts,1) if q in x],
            ordered=[n for n,x in enumerate(texts,1) if sub(q,x)],
            max_chars=[sum((Counter(q)&Counter(x)).values()) for x in texts])
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
