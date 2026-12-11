LIB="https://www.lib.nthu.edu.tw/library/department/lrs/exam/ls"
NYCU="https://calculus.math.nycu.edu.tw/userfiles/calculusmathch/files/"
SRC = {
 "nthu107": dict(school="清華",year="107",label="清華 107 學年度 生醫院丙組 微積分",url="https://master.get.com.tw/exam/Download.ashx?iP=83038&iDP=48048&iS=260",local="pdf/nthu_107.pdf",note="第三方鏡像（大碩 get.com.tw）"),
 "nthu108": dict(school="清華",year="108",label="清華 108 學年度 生醫院丙組 微積分",url="https://master.get.com.tw/exam/Download.ashx?iP=84603&iDP=56126&iS=260",local="pdf/nthu_108.pdf",note="第三方鏡像（大碩 get.com.tw）"),
 "nthu109": dict(school="清華",year="109",label="清華 109 學年度 生醫院丙組 微積分",url="https://master.get.com.tw/exam/Download.ashx?iP=88479&iDP=60218&iS=260",local="pdf/nthu_109.pdf",note="第三方鏡像（大碩 get.com.tw）"),
 "nthu110": dict(school="清華",year="110",label="清華 110 學年度 生命科學院丙組 微積分",url="https://yamol.tw/exam-110%E5%B9%B4++110+%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8%E7%A2%A9%E5%A3%AB%E7%8F%AD%E8%80%83%E8%A9%A6%E5%85%A5%E5%AD%B8%E8%A9%A6%E9%A1%8C_%E7%94%9F%E5%91%BD%E7%A7%91%E5%AD%B8%E9%99%A2%E4%B8%99%E7%B5%84%E5%BE%AE%E7%A9%8D%E5%88%861045-104516.htm",local=None,note="第三方轉錄（阿摩 yamol），非原卷；部分題目缺圖"),
 "nthu111": dict(school="清華",year="111",label="清華 111 學年度 生醫院丙組 微積分",url=LIB+"/111/0601.pdf",local="pdf/nthu_111.pdf",note="清華圖書館官方考古題"),
 "nthu112": dict(school="清華",year="112",label="清華 112 學年度 生醫院丙組 微積分",url=LIB+"/112/0601.pdf",local="pdf/nthu_112.pdf",note="清華圖書館官方考古題"),
 "nthu114": dict(school="清華",year="114",label="清華 114 學年度 生醫院丙組 微積分",url=LIB+"/114/0601.pdf",local="pdf/nthu_114.pdf",note="清華圖書館官方考古題"),
 "nthu115": dict(school="清華",year="115",label="清華 115 學年度 生醫院丙組 微積分",url=LIB+"/115/0601.pdf",local="pdf/nthu_115.pdf",note="清華圖書館官方考古題"),
 "nycu114F": dict(school="交大",year="114",label="陽明交大 114 學年度 微積分甲(一) 會考（A 卷）",url=NYCU+"20260724105815153.pdf",local="pdf/nycu_114F_exam.pdf",note="陽明交大微積分教學資訊網；答案 "+NYCU+"20260724105836814.pdf"),
 "nycu114S": dict(school="交大",year="114",label="陽明交大 114 學年度 微積分甲(二) 會考（A 卷）",url=NYCU+"20260724163627246.pdf",local="pdf/nycu_114S_exam.pdf",note="陽明交大微積分教學資訊網；答案 "+NYCU+"20260724163648152.pdf"),
}
TOPICS = [
 ("t1","極限與黎曼和"),("t2","判斷敘述真偽（反例與定理）"),("t3","微分計算與應用"),
 ("t4","積分技巧與微積分基本定理"),("t5","積分應用與微分方程"),("t6","數列與級數"),("t7","多變數、向量與重積分"),
]
def P(id,src,q,diff,topic,stmt,sol):
    return dict(id=id,src=src,q=q,diff=diff,topic=topic,stmt=stmt,sol=sol,kind="past")
def E(id,diff,topic,stmt,sol):
    return dict(id=id,src=None,q=None,diff=diff,topic=topic,stmt=stmt,sol=sol,kind="ext")
NTUP="https://exam.lib.ntu.edu.tw/sites/default/files/exam//undergra/"
for _y,_f in [("115","115/115-16.pdf"),("114","114/114-16.pdf"),("113","113/16.pdf"),("112","112/112-17.pdf"),("111","111/111-17.pdf")]:
    SRC["ntu"+_y]=dict(school="台大",year=_y,label=f"台大 {_y} 學年度 轉學生招生考試 微積分(B)",url=NTUP+_f,local=f"pdf/ntu_{_y}.pdf",note="臺灣大學考古題網（官方，exam.lib.ntu.edu.tw）")
SRC["ntu109"]=dict(school="台大",year="109",label="台大 109 學年度 轉學生招生考試 微積分(B)",url="https://exam.lib.ntu.edu.tw/sites/default/files/exam/undergra/109/109_exam_19.pdf",local="pdf/ntu_109.pdf",note="臺灣大學考古題網（官方，exam.lib.ntu.edu.tw）")
