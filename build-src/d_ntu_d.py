# 台大轉學考 微積分(B) 109 PART 1
from common import P
R,B,A="研究所程度","基礎","進階"
D=[
P("T109-1A","ntu109","1(a)",R,"t1",r"""求 \(\displaystyle\lim_{x\to\infty}\left(1+\frac3x\right)^{[x]}\)，\([x]\) 為不超過 \(x\) 的最大整數。""",[
r"""寫 \([x]=x-\{x\}\)，\(0\le\{x\}<1\)。所以 \(\left(1+\frac3x\right)^{[x]}=\left(1+\frac3x\right)^x\cdot\left(1+\frac3x\right)^{-\{x\}}\)。""",
r"""第一因子 \(\to e^3\)（\(\lim(1+\frac ax)^x=e^a\)）。第二因子介於 \(\left(1+\frac3x\right)^{-1}\) 與 1 之間，夾擠 \(\to1\)。答 \(\boxed{e^3}\)。"""]),
P("T109-1B","ntu109","1(b)",R,"t1",r"""求 \(\displaystyle\lim_{x\to0}(\cos ax)^{\frac1{1-\cos bx}}\)，\(ab\neq0\)。""",[
r"""取對數：\(\frac{\ln\cos ax}{1-\cos bx}\)。泰勒：\(\cos ax=1-\frac{a^2x^2}2+O(x^4)\)，\(\ln\cos ax=-\frac{a^2x^2}2+O(x^4)\)；\(1-\cos bx=\frac{b^2x^2}2+O(x^4)\)。""",
r"""比值 \(\to-\frac{a^2}{b^2}\)，答 \(\boxed{e^{-a^2/b^2}}\)。"""]),
P("T109-1C","ntu109","1(c)",R,"t1",r"""求 \(\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac1{2n\sqrt{1-(\frac i{2n})^2}}\)。""",[
r"""\(=\frac12\cdot\frac1n\sum h\!\left(\frac in\right)\)，\(h(x)=\frac1{\sqrt{1-x^2/4}}\) 在 \([0,1]\) 連續，黎曼和 \(\to\frac12\int_0^1\frac{dx}{\sqrt{1-x^2/4}}\)。""",
r"""\(\int_0^1\frac{dx}{\sqrt{1-x^2/4}}=\left[2\sin^{-1}\frac x2\right]_0^1=\frac\pi3\)。答 \(\boxed{\frac\pi6}\)。"""]),
P("T109-2A","ntu109","2(a)",R,"t3",r"""\(f(x)=[\ln(1+x^2)]^x\)，求 \(f'(x)\)。""",[
r"""\(x\neq0\) 時底數 \(>0\)。對數微分：\(\ln f=x\ln(\ln(1+x^2))\)。""",
r"""右邊微分：乘積法則 \(\ln(\ln(1+x^2))+x\cdot\frac{d}{dx}\ln(\ln(1+x^2))\)；後者是三層連鎖律：\(\frac1{\ln(1+x^2)}\cdot\frac1{1+x^2}\cdot2x\)。""",
r"""\[f'(x)=[\ln(1+x^2)]^x\left(\ln\ln(1+x^2)+\frac{2x^2}{(1+x^2)\ln(1+x^2)}\right).\]"""]),
P("T109-2B","ntu109","2(b)",R,"t3",r"""\(x^3-y^2+y^3=x\)。在 \((0,1)\) 求 \(\frac{d^2y}{dx^2}\)。""",[
r"""一次隱微分：\(3x^2-2yy'+3y^2y'=1\)（\(y^2\to2yy'\)、\(y^3\to3y^2y'\)，連鎖律）。代 \((0,1)\)：\(-2y'+3y'=1\Rightarrow y'=1\)。""",
r"""二次：對 \(-2yy'\) 用乘積法則得 \(-2y'^2-2yy''\)；對 \(3y^2y'\) 得 \(6yy'^2+3y^2y''\)。整式：\(6x-2y'^2-2yy''+6yy'^2+3y^2y''=0\)。""",
r"""代 \(x=0,y=1,y'=1\)：\(-2-2y''+6+3y''=0\Rightarrow y''=\boxed{-4}\)。"""]),
P("T109-2C","ntu109","2(c)",R,"t7",r"""\(f(x,y,z)=\displaystyle\int_z^{x^y}e^{\sqrt t}dt\)，求 \(\nabla f\)。""",[
r"""令 \(\varphi(t)=e^{\sqrt t}\)。FTC＋連鎖律：\(f_x=\varphi(x^y)\cdot\frac{\partial x^y}{\partial x}=e^{\sqrt{x^y}}\,yx^{y-1}\)；\(f_y=e^{\sqrt{x^y}}\,x^y\ln x\)（\(x^y=e^{y\ln x}\)）；\(f_z=-e^{\sqrt z}\)。""",
r"""\(\nabla f=\left(yx^{y-1}e^{\sqrt{x^y}},\ x^y\ln x\,e^{\sqrt{x^y}},\ -e^{\sqrt z}\right)\)（\(x>0\)，\(z\ge0\)）。"""]),
P("T109-2D","ntu109","2(d)",R,"t7",r"""\(f(x,y)=\frac{\sin(x^2y)}{x^2+y^2}\)，\(f(0,0)=0\)。求沿 \(\mathbf u=(\cos\theta,\sin\theta)\) 在原點的方向導數。""",[
r"""定義：\(\lim_{t\to0}\frac{f(t\cos\theta,t\sin\theta)}t=\lim\frac{\sin(t^3\cos^2\theta\sin\theta)}{t^3}=\boxed{\cos^2\theta\sin\theta}\)（\(\frac{\sin w}w\to1\)）。"""]),
P("T109-3","ntu109","3",A,"t4",r"""\(f(x)=|x|-1\)（\(-1\le x\le3\)），\(f(x)=(x-6)^2-4\)（\(3<x\le10\)）；\(g(x)=\int_0^xf(t)dt\)。(a) 選出正確敘述：i. \(g\) 在 3 不連續；ii. \(g\) 在 3 不可微；iii. \(g\) 在 0 可微且 \(g'(0)=-1\)；iv. \(-1\le x<0\) 時 \(g(x)<0\)。(b) \(g\) 的局部極小發生在 \(x=\)？(c) \(y=g(x)\) 的反曲點 \(x\) 座標？""",[
r"""\(f\) 在 3 有跳躍：左 \(2\)、右 \(5\)。積分函數總是連續（i 錯）。在 \(f\) 連續處，FTC 給 \(g'=f\)；在 3，左右導數分別為 2 與 5，不可微（ii 對）。\(g'(0)=f(0)=-1\)（iii 對）。\(-1\le x<0\)：\(g(x)=-\int_x^0f\)，而 \(f=-t-1\le0\) 在 \([x,0]\)，所以 \(g(x)\ge0\)（實際 \(>0\)），iv 錯。(a) 答：ii、iii。""",
r"""(b) \(g'=f\) 由負變正處是局部極小：\(f=|x|-1\) 在 \(x=1\) 由負變正；\((x-6)^2-4\) 在 4 由正變負（極大）、在 8 由負變正（極小）。答 \(x=1,8\)。""",
r"""(c) 凹性看 \(g'=f\) 的增減：\((-1,0)\) 遞減、\((0,3)\) 遞增、\((3,6)\) 遞減、\((6,10)\) 遞增。凹性在 \(x=0,3,6\) 改變。答 \(x=0,3,6\)。<span class="note">備註：</span>\(x=3\) 處 \(g\) 不可微（尖角），若教科書要求反曲點有切線，則只有 0、6。"""]),
P("T109-4","ntu109","4",R,"t3",r"""高 2 m 的直立圍籬距離牆 1 m。從牆越過圍籬到地面的梯子最短長度？""",[
r"""設梯子著地點在圍籬外 \(x\) m（\(x>0\)），梯子過圍籬頂。相似三角形：牆上高度 \(h=\frac{2(1+x)}x\)。長度平方 \(L^2=(1+x)^2\left(1+\frac4{x^2}\right)\)。""",
r"""對 \(\ln L^2=2\ln(1+x)+\ln(1+4x^{-2})\) 微分：\(\frac2{1+x}-\frac{8/x^3}{1+4/x^2}=\frac2{1+x}-\frac8{x(x^2+4)}=0\Rightarrow x(x^2+4)=4(1+x)\Rightarrow x^3=4\)。""",
r"""唯一臨界點 \(x=\sqrt[3]4\)；\(x\to0^+\) 或 \(\infty\) 時 \(L\to\infty\)，故為最小。\(\frac4{x^2}=\sqrt[3]4\)，\(L=(1+\sqrt[3]4)\sqrt{1+\sqrt[3]4}=\boxed{(1+\sqrt[3]4)^{3/2}}\approx4.16\) m。"""]),
P("T109-5A","ntu109","5(a)",R,"t4",r"""計算 \(\displaystyle\int_0^\infty\frac{2x-3}{(x-1)(x^2+4)}dx\)。""",[
r"""注意 \(x=1\) 在積分區間內，是瑕點。部分分式：\(\frac{2x-3}{(x-1)(x^2+4)}=\frac{-1/5}{x-1}+\frac{\frac15x+\frac{11}5}{x^2+4}\)（\(A=\frac{2-3}{1+4}\)，比較係數得其餘）。""",
r"""在 \(x=1\) 附近被積函數 \(\sim-\frac1{5(x-1)}\)，而 \(\int_{1}^{1+\delta}\frac{dx}{x-1}\) 發散，所以由極限比較，積分<b>發散</b>。""",
r"""<span class="note">備註：</span>若忽略瑕點直接代入反導函數會得到錯誤的有限值；本題的考點正是檢查被積函數在區間內是否有奇點。"""]),
P("T109-5B","ntu109","5(b)",B,"t4",r"""求 \(\displaystyle\int\frac{dx}{\sqrt{x^2-6x}}\)。""",[
r"""配方 \(x^2-6x=(x-3)^2-9\)；\(\int\frac{du}{\sqrt{u^2-9}}=\ln|u+\sqrt{u^2-9}|+C\)（\(u=3\sec\theta\) 推得）。答 \(\ln\left|x-3+\sqrt{x^2-6x}\right|+C\)。"""]),
P("T109-5C","ntu109","5(c)",R,"t4",r"""求 \(\displaystyle\int\sin^{-1}(\sqrt x)\,dx\)。""",[
r"""令 \(u=\sqrt x\)，\(dx=2u\,du\)：\(\int2u\sin^{-1}u\,du\)。分部：\(=u^2\sin^{-1}u-\int\frac{u^2}{\sqrt{1-u^2}}du\)。""",
r"""\(\int\frac{u^2}{\sqrt{1-u^2}}du\)（\(u=\sin\theta\)）\(=\frac12(\sin^{-1}u-u\sqrt{1-u^2})\)。""",
r"""答 \(\left(x-\frac12\right)\sin^{-1}\sqrt x+\frac12\sqrt{x-x^2}+C\)。驗算：微分後化簡為 \(\sin^{-1}\sqrt x\)。"""]),
P("T109-6A","ntu109","6(a)",R,"t7",r"""\(\iint_Dy\,dA\)，\(D\) 為第一象限中介於圓 \(x^2+y^2=4\) 與 \((x-1)^2+y^2=1\) 之間的區域。""",[
r"""小圓在大圓內且上半部都在第一象限。所以 \(D\)＝大圓四分之一 − 小圓上半。""",
r"""大圓四分之一：\(\int_0^{\pi/2}\int_0^2r\sin\theta\cdot r\,dr\,d\theta=\frac83\)。小圓上半圓：面積 \(\frac\pi2\)、形心 \(\bar y=\frac4{3\pi}\)，\(\iint y=\frac23\)。""",
r"""答 \(\frac83-\frac23=\boxed2\)。"""]),
P("T109-6B","ntu109","6(b)",R,"t7",r"""平面 \(z=3-2y\) 下方、拋物面 \(z=x^2+y^2\) 上方的立體體積。""",[
r"""交線投影：\(x^2+y^2=3-2y\iff x^2+(y+1)^2=4\)。\(V=\iint(3-2y-x^2-y^2)dA=\iint(4-x^2-(y+1)^2)dA\)。""",
r"""以 \((0,-1)\) 為中心的極座標：\(\int_0^{2\pi}\int_0^2(4-r^2)r\,dr\,d\theta=2\pi\cdot4=\boxed{8\pi}\)。"""]),
P("T109-7A","ntu109","7(a)",A,"t7",r"""\(C\) 為上半平面內從 \((1,1)\) 到 \((0,\sqrt2)\) 的平滑曲線，\(\mathbf F=\frac{x-3y}{x^2+y^2}\mathbf i+\frac{3x+y}{x^2+y^2}\mathbf j\)，求 \(\int_C\mathbf F\cdot d\mathbf r\)。""",[
r"""拆開：\(\mathbf F=\frac{(x,y)}{x^2+y^2}+3\frac{(-y,x)}{x^2+y^2}=\nabla(\ln r)+3\nabla\theta\)。在上半平面 \(\theta\in(0,\pi)\) 是連續可微函數，所以 \(\mathbf F=\nabla(\ln r+3\theta)\) 為保守場（全平面上不是，因 \(\nabla\theta\) 繞原點一圈積分 \(2\pi\)）。""",
r"""線積分基本定理：起點 \(r=\sqrt2,\theta=\frac\pi4\)；終點 \(r=\sqrt2,\theta=\frac\pi2\)。答 \(0+3\left(\frac\pi2-\frac\pi4\right)=\boxed{\frac{3\pi}4}\)。"""]),
P("T109-7B","ntu109","7(b)",R,"t7",r"""\(S\) 為球面 \(x^2+y^2+z^2=9\) 在圓錐 \(z=\sqrt{x^2+y^2}\) 上方的部分，向上定向。\(\mathbf F=\frac{x\mathbf i+y\mathbf j+z\mathbf k}{(x^2+y^2+z^2)^2}\)，求 \(\iint_S\mathbf F\cdot d\mathbf S\)。""",[
r"""在球面上單位法向（向上＝向外）\(\mathbf n=\frac{(x,y,z)}3\)，\(\mathbf F\cdot\mathbf n=\frac{\rho^2/3}{\rho^4}=\frac1{27}\)（\(\rho=3\)）。""",
r"""球冠 \(\varphi\le\frac\pi4\) 面積 \(\int_0^{2\pi}\int_0^{\pi/4}9\sin\varphi\,d\varphi\,d\theta=18\pi\left(1-\frac{\sqrt2}2\right)\)。""",
r"""通量 \(=\frac{18\pi}{27}\left(1-\frac{\sqrt2}2\right)=\boxed{\frac{2\pi}3\left(1-\frac{\sqrt2}2\right)}\)。"""]),
P("T109-8A","ntu109","8(a)",R,"t6",r"""求 \(\displaystyle\sum_{n=0}^\infty\frac{3^n}{(2n)!}\)。""",[
r"""\(\cosh x=\sum\frac{x^{2n}}{(2n)!}\)，\(3^n=(\sqrt3)^{2n}\)。答 \(\boxed{\cosh\sqrt3=\frac{e^{\sqrt3}+e^{-\sqrt3}}2}\)。"""]),
P("T109-8B","ntu109","8(b)",R,"t6",r"""求 \(\cos^{-1}x\) 的 Maclaurin 級數。""",[
r"""\((\sin^{-1}x)'=(1-x^2)^{-1/2}=\sum_{n\ge0}\binom{2n}n\frac{x^{2n}}{4^n}\)（二項式級數，\(|x|<1\)）。逐項積分：\(\sin^{-1}x=\sum\frac{(2n)!}{4^n(n!)^2(2n+1)}x^{2n+1}\)。""",
r"""\(\cos^{-1}x=\frac\pi2-\sin^{-1}x=\frac\pi2-\sum_{n=0}^\infty\frac{(2n)!}{4^n(n!)^2(2n+1)}x^{2n+1}=\frac\pi2-x-\frac{x^3}6-\frac{3x^5}{40}-\cdots\)，\(|x|\le1\)。"""]),
]
