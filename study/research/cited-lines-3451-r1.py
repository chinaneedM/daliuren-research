
import json
from pathlib import Path
import runpy

M=runpy.run_path(str(Path(__file__).with_name("jie-positions-3450-r1.py")))
BOOK={**M['BOOK'],**{"解":["无咎","田獲三狐得黃矢貞吉","負且乘致寇至貞吝","解而拇朋至斯孚","君子惟有解吉有孚于小人","公用射隼于高墉之上獲之无不利"],"小過":["飛鳥以凶","過其祖遇其妣不及其君遇其臣无咎","弗過防之從或戕之凶","无咎弗過遇之往厲必戒勿用永貞","密雲不雨自我西郊公弋取彼在穴","弗遇過之飛鳥離之凶是謂災眚"],"困":["臀困于株木入于幽谷三歲不覿","困于酒食朱紱方來利用亨祀征凶无咎","困于石據于蒺蔾入于其宮不見其妻凶","來荼荼困于金轝吝有終","劓刖困于赤紱乃徐有說利用祭祀","困于葛藟于臲卼曰動悔有悔征吉"],"隨":["官有渝貞吉出門交有功","係小子失丈夫","係丈夫失小子隨有求得利居貞","隨有獲貞凶有孚在道以明何咎","孚于嘉吉","拘係之乃從維之王用亨于西山"],"家人":["閑有家悔亡","无攸遂在中饋貞吉","家人嗃嗃悔厲吉婦子嘻嘻終吝","富家大吉","王假有家勿恤吉","有孚威如終吉"],"復":["不遠復无祇悔元吉","休復吉","頻復厲无咎","中行獨復","敦復无悔","迷復凶有災眚用行師終有大敗以其國君凶至于十年不克征"],"巽":["進退利武人之貞","巽在牀下用史巫紛若吉无咎","頻巽吝","悔亡田獲三品","貞吉悔亡无不利无初有終先庚三日後庚三日吉","巽在牀下喪其資斧貞凶"]}}
CLAIMS=[*M['QUOTES'][:6],*M['QUOTES'][7:],
        ('小過',6,'災眚'),('困',3,'困于石'),('隨',3,'係丈夫失小人'),('隨',2,'小子失丈夫'),
        ('家人',4,'富家大吉'),('家人',3,'婦子嘻嘻終吝'),('復',5,'敦復无悔'),('巽',6,'喪其資斧貞凶')]


def audit():
    rows={}
    for g,i,q in CLAIMS:
        exact=[]
        ordered=[]
        for name,lines in BOOK.items():
            for n,x in enumerate(lines,1):
                if q in x:
                    exact.append(name+str(n))
                if M['sub'](q,x):
                    ordered.append(name+str(n))
        rows[q]=dict(claim=g+str(i),exact=exact,ordered=ordered)
    return dict(count={g:len(v) for g,v in BOOK.items()},rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
