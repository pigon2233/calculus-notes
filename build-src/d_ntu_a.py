# 台大轉學考 微積分(B) 115、114
from common import P
R,B,A="研究所程度","基礎","進階"
D=[
P("T115-1","ntu115","1",R,"t3",r"""設 \(f(x)=(3x)^{2x}\)，求 \(f'(1)\)。""",[
r"""底數與指數都含 \(x\)，不能直接用冪次法則或指數法則，要用<b>對數微分</b>。在 \(x>0\) 附近 \(f>0\)，取自然對數：\(\ln f(x)=2x\ln(3x)\)。""",
r"""兩邊對 \(x\) 微分。左邊用<b>連鎖律</b>：外層 \(\ln u\) 的導數是 \(\frac1u\)，內層 \(u=f(x)\) 的導數是 \(f'(x)\)，所以左邊 \(=\frac{f'(x)}{f(x)}\)。""",
r"""右邊用乘積法則：\((2x)'\ln(3x)+2x\cdot(\ln3x)'=2\ln(3x)+2x\cdot\frac{3}{3x}=2\ln(3x)+2\)（\(\ln(3x)\) 的導數也用連鎖律：\(\frac1{3x}\cdot3\)）。""",
r"""所以 \(f'(x)=f(x)\,(2\ln(3x)+2)\)。代 \(x=1\)：\(f(1)=3^2=9\)，\(f'(1)=9(2\ln3+2)=\boxed{18(1+\ln3)}\)。"""]),
P("T115-2","ntu115","2",R,"t3",r"""曲線 \(x^3+y^3=4xy+1\) 在點 \((1,2)\) 的切線斜率為何？""",[
r"""先檢查點在曲線上：\(1+8=9=4\cdot2+1\)。""",
r"""<b>隱微分</b>：把 \(y\) 看成 \(x\) 的函數 \(y(x)\)，兩邊對 \(x\) 微分。<br>・\(x^3\) 的導數是 \(3x^2\)。<br>・\(y^3\) 是「\(u^3\) 套上 \(u=y(x)\)」，連鎖律：\(3y^2\cdot y'\)（不要漏掉 \(y'\)）。<br>・\(4xy\) 是乘積：\(4(1\cdot y+x\cdot y')\)。<br>・常數 1 的導數為 0。""",
r"""得 \(3x^2+3y^2y'=4y+4xy'\)，把含 \(y'\) 的項移到左邊：\(y'(3y^2-4x)=4y-3x^2\)，\(y'=\frac{4y-3x^2}{3y^2-4x}\)。""",
r"""代 \((1,2)\)：\(y'=\frac{8-3}{12-4}=\boxed{\frac58}\)。（隱函數定理條件：\(F_y=3y^2-4x=8\neq0\)，所以此處 \(y\) 確實是 \(x\) 的可微函數。）"""]),
P("T115-3","ntu115","3",R,"t1",r"""求 \(\displaystyle\lim_{x\to0}\frac{x-\sin x}{(1-\cos x)\ln(1-3x)}\)。""",[
r"""用泰勒展開找每個因子的「主項」（最低次項）：<br>\(\sin x=x-\frac{x^3}6+O(x^5)\Rightarrow x-\sin x=\frac{x^3}6+O(x^5)\)；<br>\(\cos x=1-\frac{x^2}2+O(x^4)\Rightarrow1-\cos x=\frac{x^2}2+O(x^4)\)；<br>\(\ln(1+u)=u+O(u^2)\)，\(u=-3x\Rightarrow\ln(1-3x)=-3x+O(x^2)\)。""",
r"""分母 \(=\frac{x^2}2(-3x)(1+O(x))=-\frac32x^3(1+O(x))\)，分子 \(=\frac{x^3}6(1+O(x^2))\)。""",
r"""相除後 \(x^3\) 約掉：極限 \(=\frac{1/6}{-3/2}=\boxed{-\frac19}\)。"""]),
P("T115-4","ntu115","4",R,"t3",r"""函數 \((2x-3)e^{-2x}\) 的圖形的反曲點 \((x,y)\) 為何？""",[
r"""\(f=(2x-3)e^{-2x}\)。乘積法則，且 \((e^{-2x})'=-2e^{-2x}\)（連鎖律）：\(f'=2e^{-2x}-2(2x-3)e^{-2x}=e^{-2x}(8-4x)\)。""",
r"""再微分一次：\(f''=-2e^{-2x}(8-4x)+e^{-2x}(-4)=e^{-2x}(8x-20)\)。""",
r"""\(e^{-2x}>0\)，所以 \(f''\) 與 \(8x-20\) 同號：\(x<\frac52\) 時凹向下、\(x>\frac52\) 時凹向上，凹性在 \(x=\frac52\) 改變，是反曲點。\(f(\frac52)=2e^{-5}\)。答：\(\boxed{(\frac52,\,2e^{-5})}\)。"""]),
P("T115-5","ntu115","5",B,"t4",r"""求 \(\displaystyle\int_0^\pi\sin^2\theta\cos^2\theta\,d\theta\)。""",[
r"""\(\sin\theta\cos\theta=\frac12\sin2\theta\)，所以被積函數 \(=\frac14\sin^22\theta=\frac14\cdot\frac{1-\cos4\theta}2\)。""",
r"""\(\int_0^\pi\frac{1-\cos4\theta}8d\theta=\frac\pi8-\frac18\left[\frac{\sin4\theta}4\right]_0^\pi=\boxed{\frac\pi8}\)。"""]),
P("T115-6","ntu115","6",B,"t4",r"""求 \(\displaystyle\int\frac{\ln x}{\sqrt x}dx\)。""",[
r"""分部積分 \(\int u\,dv=uv-\int v\,du\)：取 \(u=\ln x\)（微分後變簡單），\(dv=x^{-1/2}dx\)，則 \(du=\frac{dx}x\)，\(v=2\sqrt x\)。""",
r"""\(=2\sqrt x\ln x-\int2\sqrt x\cdot\frac1xdx=2\sqrt x\ln x-\int2x^{-1/2}dx=\boxed{2\sqrt x\ln x-4\sqrt x+C}\)。驗算：微分得 \(\frac{\ln x}{\sqrt x}+\frac2{\sqrt x}-\frac2{\sqrt x}\)。"""]),
P("T115-7","ntu115","7",R,"t5",r"""區域由 \(y=\sqrt[3]x\)、\(y=2\)、\(x=0\) 所圍，繞 \(y\) 軸旋轉，求體積。""",[
r"""畫圖：\(y=\sqrt[3]x\iff x=y^3\)。區域是 \(0\le y\le2\)、\(0\le x\le y^3\)（在 \(y\) 軸與曲線之間）。""",
r"""繞 \(y\) 軸，用水平切片（圓盤法）：在高度 \(y\) 的截面是半徑 \(x=y^3\) 的圓盤。""",
r"""\(V=\pi\int_0^2(y^3)^2dy=\pi\frac{2^7}7=\boxed{\frac{128\pi}7}\)。"""]),
P("T115-8","ntu115","8",B,"t5",r"""解初值問題 \(\frac{dy}{dx}=x-y\)，\(y(0)=5\)。""",[
r"""改寫成一階線性：\(y'+y=x\)。積分因子 \(\mu=e^{\int1dx}=e^x\)。""",
r"""\((e^xy)'=e^xy'+e^xy=xe^x\)。積分（分部）：\(e^xy=(x-1)e^x+C\)，\(y=x-1+Ce^{-x}\)。""",
r"""\(y(0)=-1+C=5\Rightarrow C=6\)。答 \(\boxed{y=x-1+6e^{-x}}\)。"""]),
P("T115-9","ntu115","9",R,"t6",r"""\(\tan^{-1}(x^2)\) 在 \(x=0\) 的泰勒級數的第 3 個非零項（整項，不只係數）為何？""",[
r"""\(\frac1{1+u^2}=\sum(-1)^nu^{2n}\)（\(|u|<1\)），逐項積分：\(\tan^{-1}u=u-\frac{u^3}3+\frac{u^5}5-\cdots\)。""",
r"""代 \(u=x^2\)：\(x^2-\frac{x^6}3+\frac{x^{10}}5-\cdots\)。第 3 個非零項 \(\boxed{\frac{x^{10}}5}\)。"""]),
P("T115-10","ntu115","10",R,"t6",r"""把 \(\displaystyle\int_0^1e^{-x^2}dx\) 表示成級數。""",[
r"""\(e^{-x^2}=\sum_{n\ge0}\frac{(-x^2)^n}{n!}\)，收斂半徑無限大，在 \([0,1]\) 上均勻收斂，可逐項積分。""",
r"""\(\int_0^1x^{2n}dx=\frac1{2n+1}\)，所以 \(\boxed{\displaystyle\sum_{n=0}^\infty\frac{(-1)^n}{n!(2n+1)}}\)。"""]),
P("T115-11","ntu115","11",R,"t5",r"""極座標曲線 \(r=\sin(3\theta)\) 圍成三片花瓣，總面積為何？""",[
r"""三葉玫瑰線在 \(\theta\in[0,\pi]\) 恰好畫完三片花瓣各一次（\(r<0\) 的部分畫的是另一片花瓣）。""",
r"""\(A=\frac12\int_0^\pi\sin^23\theta\,d\theta=\frac12\cdot\frac\pi2=\boxed{\frac\pi4}\)（\(\sin^2\) 在完整週期上平均 \(\frac12\)）。"""]),
P("T115-12","ntu115","12",A,"t7",r"""計算 \(\displaystyle\int_{-2}^2\int_0^{\sqrt{4-x^2}}\int_{\sqrt{x^2+y^2}}^{\sqrt{8-x^2-y^2}}y\sqrt{x^2+y^2+z^2}\,dz\,dy\,dx\)。""",[
r"""辨認區域：\(y\ge0\) 的半圓盤（半徑 2）上方，\(z\) 從圓錐 \(z=\sqrt{x^2+y^2}\) 到球面 \(x^2+y^2+z^2=8\)。圓錐與球交於 \(r=2\)，與投影相符。""",
r"""<b>球座標</b>：圓錐 \(z=r\iff\varphi=\frac\pi4\)，球 \(\rho=\sqrt8\)，\(y\ge0\iff\theta\in[0,\pi]\)。\(y=\rho\sin\varphi\sin\theta\)，\(\sqrt{x^2+y^2+z^2}=\rho\)，\(dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta\)。""",
r"""\[\int_0^\pi\sin\theta\,d\theta\int_0^{\pi/4}\sin^2\varphi\,d\varphi\int_0^{\sqrt8}\rho^4d\rho=2\cdot\left(\frac\pi8-\frac14\right)\cdot\frac{(\sqrt8)^5}5.\]""",
r"""\((\sqrt8)^5=128\sqrt2\)，結果 \(\boxed{\frac{32\sqrt2(\pi-2)}5}\approx10.33\)。數值驗證一致。"""]),
P("T115-13A","ntu115","13(a)",R,"t7",r"""\(f(x,y,z)=x+2y+3z\)。用拉格朗日乘數法求 \(f\) 在橢球面 \(x^2+y^2+4z^2=4\) 上的絕對最大值與最小值。""",[
r"""橢球面有界閉（緊緻），\(f\) 連續，由<b>極值定理</b>最大最小值存在；限制函數 \(g=x^2+y^2+4z^2\) 的梯度 \((2x,2y,8z)\) 在橢球面上不為零，所以極值點滿足 \(\nabla f=\lambda\nabla g\)。""",
r"""\((1,2,3)=\lambda(2x,2y,8z)\Rightarrow x=\frac1{2\lambda}\)，\(y=\frac1\lambda\)，\(z=\frac3{8\lambda}\)（\(\lambda\ne0\)）。""",
r"""代入限制：\(\frac1{4\lambda^2}+\frac1{\lambda^2}+\frac{9}{16\lambda^2}=\frac{29}{16\lambda^2}=4\Rightarrow\lambda=\pm\frac{\sqrt{29}}8\)。""",
r"""\(f=\frac1{2\lambda}+\frac2\lambda+\frac9{8\lambda}=\frac{29}{8\lambda}=\pm\sqrt{29}\)。最大值 \(\boxed{\sqrt{29}}\)，最小值 \(\boxed{-\sqrt{29}}\)。"""]),
P("T115-13B","ntu115","13(b)",A,"t7",r"""\(g(x,y)=x+2y+\frac32\sqrt{4-x^2-y^2}\)。求 \(g\) 的所有臨界點並用二階偏導判別法分類。""",[
r"""定義域 \(x^2+y^2\le4\)；在內部 \(x^2+y^2<4\) 可微。令 \(s=\sqrt{4-x^2-y^2}\)。連鎖律：\(\frac{\partial s}{\partial x}=\frac{-2x}{2s}=-\frac xs\)，同理 \(\frac{\partial s}{\partial y}=-\frac ys\)。""",
r"""\(g_x=1-\frac32\cdot\frac xs\)，\(g_y=2-\frac32\cdot\frac ys\)。令兩者為 0：\(x=\frac{2s}3\)，\(y=\frac{4s}3\)。代回 \(s^2=4-x^2-y^2=4-\frac{20s^2}9\Rightarrow s=\frac6{\sqrt{29}}\)，所以唯一臨界點 \(\left(\frac4{\sqrt{29}},\frac8{\sqrt{29}}\right)\)。（圓周 \(x^2+y^2=4\) 上偏導不存在，那些點也算臨界點，但不在開集內，二階判別法不適用。）""",
r"""二階：\(\frac{\partial}{\partial x}\frac xs=\frac{s-x\cdot(-x/s)}{s^2}=\frac{s^2+x^2}{s^3}\)，\(\frac{\partial}{\partial y}\frac xs=\frac{xy}{s^3}\)。所以 \(g_{xx}=-\frac32\frac{s^2+x^2}{s^3}\)，\(g_{yy}=-\frac32\frac{s^2+y^2}{s^3}\)，\(g_{xy}=-\frac32\frac{xy}{s^3}\)。""",
r"""\(D=g_{xx}g_{yy}-g_{xy}^2=\frac94\cdot\frac{(s^2+x^2)(s^2+y^2)-x^2y^2}{s^6}=\frac94\cdot\frac{s^2(s^2+x^2+y^2)}{s^6}>0\)，且 \(g_{xx}<0\) ⇒ <b>相對極大</b>，值 \(\frac{4+16}{\sqrt{29}}+\frac32\cdot\frac6{\sqrt{29}}=\sqrt{29}\)。""",
r"""與 (a) 對照：\(z=\frac s2\) 正是上半橢球面，\(g\) 就是 \(f\) 限制在上半橢球面，所以最大值同為 \(\sqrt{29}\)。"""]),
P("T115-14","ntu115","14",A,"t7",r"""\(C\) 為頂點 \((2,0),(0,1),(-2,0),(0,-1)\) 的平行四邊形，逆時針。用 Green 定理與變數變換計算 \(\displaystyle\int_Ce^{x^2-4y^2}dx+2e^{x^2-4y^2}dy\)：(a) 敘述 Green 定理；(b) 對 \(u=x+2y\)、\(v=x-2y\) 求 \(\frac{\partial(x,y)}{\partial(u,v)}\)；(c) 化成二重積分並計算。""",[
r"""(a) <b>Green 定理</b>：\(C\) 為分段平滑、逆時針的簡單封閉曲線，圍成區域 \(D\)，\(P,Q\) 在含 \(D\) 的開集上有連續偏導數，則 \(\oint_CP\,dx+Q\,dy=\iint_D(Q_x-P_y)\,dA\)。""",
r"""(b) \(\frac{\partial(u,v)}{\partial(x,y)}=\det\begin{pmatrix}1&2\\1&-2\end{pmatrix}=-4\)，所以 \(\frac{\partial(x,y)}{\partial(u,v)}=-\frac14\)（反函數的 Jacobian 互為倒數）。""",
r"""(c) \(P=e^{x^2-4y^2}\)，\(Q=2e^{x^2-4y^2}\)。連鎖律：\(Q_x=2e^{x^2-4y^2}\cdot2x\)，\(P_y=e^{x^2-4y^2}\cdot(-8y)\)。\(Q_x-P_y=(4x+8y)e^{x^2-4y^2}=4u\,e^{uv}\)（因 \(x^2-4y^2=(x+2y)(x-2y)=uv\)）。""",
r"""頂點對應 \((u,v)\)：\((2,2),(2,-2),(-2,-2),(-2,2)\)，所以 \(D\) 對應正方形 \([-2,2]^2\)。\(dA=\left|-\frac14\right|du\,dv\)。""",
r"""\(\iint4ue^{uv}\cdot\frac14\,du\,dv=\int_{-2}^2\int_{-2}^2ue^{uv}dv\,du\)。被積函數在 \((u,v)\mapsto(-u,-v)\) 下變號，正方形對此對稱，所以積分 \(=\boxed0\)。（直接算：\(\int_{-2}^2ue^{uv}dv=e^{2u}-e^{-2u}\)，對 \(u\) 是奇函數。）"""]),
# ---- 114 ----
P("T114-1","ntu114","1",R,"t1",r"""求 \(\displaystyle\lim_{x\to0^+}\left(1-\frac{\sin x}x\right)^{1/\ln x}\)。""",[
r"""冪次型：取對數。\(L=\lim\frac{\ln(1-\frac{\sin x}x)}{\ln x}\)。""",
r"""泰勒：\(\frac{\sin x}x=1-\frac{x^2}6+O(x^4)\)，所以 \(1-\frac{\sin x}x=\frac{x^2}6(1+O(x^2))\)。取對數：\(\ln\left(1-\frac{\sin x}x\right)=2\ln x-\ln6+\ln(1+O(x^2))\)，最後一項 \(\to0\)。""",
r"""\(L=\lim\frac{2\ln x-\ln6+o(1)}{\ln x}=2\)（\(\ln x\to-\infty\)）。原式 \(=\boxed{e^2}\)。"""]),
P("T114-2AB","ntu114","2(a)(b)",R,"t6",r"""\(f(x)=\displaystyle\int_1^{x-1}e^{-(t-1)^2}dt\)。(a) 求 \(e^{-x^2}\) 在 \(a=0\) 的泰勒級數。(b) 求 \(f(x)\) 在 \(a=2\) 的泰勒級數。""",[
r"""(a) \(e^u=\sum\frac{u^n}{n!}\)，代 \(u=-x^2\)：\(e^{-x^2}=\sum_{n\ge0}\frac{(-1)^nx^{2n}}{n!}\)，對所有 \(x\) 成立。""",
r"""(b) 代換 \(s=t-1\)：\(f(x)=\int_0^{x-2}e^{-s^2}ds\)。冪級數可逐項積分：\[f(x)=\sum_{n\ge0}\frac{(-1)^n(x-2)^{2n+1}}{n!(2n+1)}.\]"""]),
P("T114-2C","ntu114","2(c)",A,"t1",r"""(c) 求 \(\displaystyle\lim_{x\to2}\frac{f(x)-\tan^{-1}(x-2)}{(x-2)^4\ln(2x-3)}\)。""",[
r"""令 \(u=x-2\)。由 (b)：\(f=u-\frac{u^3}3+\frac{u^5}{10}-\cdots\)；\(\tan^{-1}u=u-\frac{u^3}3+\frac{u^5}5-\cdots\)。""",
r"""分子 \(=\left(\frac1{10}-\frac15\right)u^5+O(u^7)=-\frac{u^5}{10}+O(u^7)\)。分母：\(\ln(2x-3)=\ln(1+2u)=2u+O(u^2)\)，所以分母 \(=2u^5(1+O(u))\)。""",
r"""極限 \(=\frac{-1/10}{2}=\boxed{-\frac1{20}}\)。"""]),
P("T114-3","ntu114","3",R,"t3",r"""在 \((x,y)=(1,-1)\) 附近，方程式 \(e^{x^2+y}-\ln\left(\frac x{y^2}\right)=1\) 定義 \(y=y(x)\)（二次可微）。(a) 求 \(y(x)\) 在 \(x=1\) 的線性化。(b) 求 \(y''(1)\)。""",[
r"""檢查點：\(e^0-\ln1=1\)。先化簡 \(\ln\frac x{y^2}=\ln x-2\ln|y|\)，而 \(\frac{d}{dx}\ln|y|=\frac{y'}y\)。""",
r"""<b>一次隱微分</b>：\(e^{x^2+y}\) 是 \(e^{w}\) 套 \(w=x^2+y(x)\)，連鎖律給 \(e^{x^2+y}(2x+y')\)。所以 \(e^{x^2+y}(2x+y')-\frac1x+\frac{2y'}y=0\)。""",
r"""代 \(x=1,y=-1\)（\(e^{x^2+y}=1\)）：\((2+y')-1+\frac{2y'}{-1}=0\Rightarrow1-y'=0\Rightarrow y'(1)=1\)。(a) 線性化 \(L(x)=-1+1\cdot(x-1)=\boxed{x-2}\)。""",
r"""<b>二次隱微分</b>：對上式再微分。<br>・\(\frac{d}{dx}[E(2x+y')]\)，\(E=e^{x^2+y}\)：乘積法則 \(=E'(2x+y')+E(2+y'')=E(2x+y')^2+E(2+y'')\)（因 \(E'=E(2x+y')\)）。<br>・\(\frac{d}{dx}(-\frac1x)=\frac1{x^2}\)。<br>・\(\frac{d}{dx}\frac{2y'}y=\frac{2(y''y-y'^2)}{y^2}\)（商法則）。""",
r"""代 \(x=1,y=-1,y'=1,E=1\)：\(9+(2+y'')+1+2(-y''-1)=0\Rightarrow10-y''=0\)，\(y''(1)=\boxed{10}\)。數值驗證一致。"""]),
P("T114-4","ntu114","4",R,"t4",r"""求 \(\displaystyle\int_0^2\sqrt{\frac{4-x}x}\,dx\)。""",[
r"""\(x=0\) 是瑕點，被積函數 \(\sim\frac2{\sqrt x}\)，可積。代換 \(x=4\sin^2\theta\)（\(\theta\in[0,\frac\pi4]\)），\(dx=8\sin\theta\cos\theta\,d\theta\)，\(\sqrt{\frac{4-x}x}=\frac{\cos\theta}{\sin\theta}\)。""",
r"""\(\int_0^{\pi/4}\frac{\cos\theta}{\sin\theta}\cdot8\sin\theta\cos\theta\,d\theta=8\int_0^{\pi/4}\cos^2\theta\,d\theta=4\left[\theta+\frac{\sin2\theta}2\right]_0^{\pi/4}=\boxed{\pi+2}\)。"""]),
P("T114-5A","ntu114","5(a)",R,"t7",r"""\(f\) 在 \((0,1,2)\) 附近可微，\(f(0,1,2)=10\)。曲線 \(\mathbf r_1(t)=(3t,e^{2t},2\cos t)\)、\(\mathbf r_2(t)=(\ln t,t^2,\frac2t)\) 都落在等值面 \(f=10\) 上，且 \(f_y(0,1,2)=\frac32\)。(a) 求等值面在 \((0,1,2)\) 的切平面。""",[
r"""\(\mathbf r_1(0)=(0,1,2)\)、\(\mathbf r_2(1)=(0,1,2)\)。因 \(f(\mathbf r_i(t))\equiv10\)，連鎖律：\(\nabla f\cdot\mathbf r_i'=0\)，梯度垂直兩條切向量。""",
r"""\(\mathbf r_1'(0)=(3,2,0)\)，\(\mathbf r_2'(1)=(1,2,-2)\)。外積 \((3,2,0)\times(1,2,-2)=(-4,6,4)\)，所以 \(\nabla f=k(-4,6,4)\)；由 \(f_y=\frac32\) 得 \(k=\frac14\)，\(\nabla f=(-1,\frac32,1)\)。""",
r"""切平面：\(-x+\frac32(y-1)+(z-2)=0\)，即 \(\boxed{-2x+3y+2z=7}\)。"""]),
P("T114-5B","ntu114","5(b)",A,"t7",r"""(b) \(g(x,y,z)=\dfrac{|z-2|\sin(\pi x)}{|x|+2|y-1|+|z-2|}\)（\((x,y,z)\neq(0,1,2)\)），\(g(0,1,2)=0\)，\(\mathbf u=\frac{\nabla f(0,1,2)}{|\nabla f(0,1,2)|}\)。求 \(D_{\mathbf u}g(0,1,2)\)。""",[
r"""\(\mathbf u=\frac{(-2,3,2)}{\sqrt{17}}\)。\(g\) 不一定可微，所以用<b>方向導數定義</b>：\(D_{\mathbf u}g=\lim_{h\to0}\frac{g((0,1,2)+h\mathbf u)-0}h\)。""",
r"""在 \((0,1,2)+h\mathbf u\)：\(x=-\frac{2h}{\sqrt{17}}\)，\(|y-1|=\frac{3|h|}{\sqrt{17}}\)，\(|z-2|=\frac{2|h|}{\sqrt{17}}\)。分母 \(=\frac{(2+6+2)|h|}{\sqrt{17}}\)，所以 \(g=\frac{2}{10}\sin\left(-\frac{2\pi h}{\sqrt{17}}\right)\)。""",
r"""\(\frac{g}{h}=\frac15\cdot\frac{\sin(-2\pi h/\sqrt{17})}{h}\to\frac15\cdot\left(-\frac{2\pi}{\sqrt{17}}\right)=\boxed{-\frac{2\pi}{5\sqrt{17}}}\)。"""]),
P("T114-5C","ntu114","5(c)",A,"t7",r"""(c) 設 \(f\) 限制在 \(h(x,y,z)=1\) 上於 \((0,1,2)\) 取最大值，\(h\) 可微、\(h_x(0,1,2)=6\)。用線性近似估計 \(f\) 在 \(h=0.9\) 上的最大值。""",[
r"""最大點滿足拉格朗日條件 \(\nabla f=\lambda\nabla h\)。比較 \(x\) 分量：\(-1=6\lambda\Rightarrow\lambda=-\frac16\)。""",
r"""乘數的意義：最大值 \(M(c)\) 對限制值 \(c\) 的變化率是 \(\lambda\)（理由：沿著新最大點 \(\Delta f\approx\nabla f\cdot\Delta\mathbf x=\lambda\nabla h\cdot\Delta\mathbf x\approx\lambda\Delta c\)）。""",
r"""\(M(0.9)\approx10+\lambda(0.9-1)=10+\frac1{60}\approx\boxed{10.017}\)。"""]),
P("T114-6E","ntu114","6(e)",R,"t4",r"""（第 6 題其餘小題依賴圖形，本站不收。）(e) 設 \(x>6\) 時 \(f'(x)=-\dfrac{32}{x^2+2x}-\dfrac6{x^2-6x+18}\)，求 \(\lim_{x\to\infty}f(x)-f(6)\)。""",[
r"""由微積分基本定理，\(f(x)-f(6)=\int_6^xf'(t)dt\)，所求為瑕積分 \(\int_6^\infty f'\)。""",
r"""部分分式：\(\frac{32}{x(x+2)}=16\left(\frac1x-\frac1{x+2}\right)\)，\(\int_6^M=16\ln\frac{x}{x+2}\Big|_6^M\to16\left(0-\ln\frac68\right)=16\ln\frac43\)。""",
r"""配方：\(x^2-6x+18=(x-3)^2+9\)，\(\int\frac6{(x-3)^2+9}=2\tan^{-1}\frac{x-3}3\)，從 6 到 \(\infty\)：\(2(\frac\pi2-\frac\pi4)=\frac\pi2\)。""",
r"""答：\(\boxed{-16\ln\frac43-\frac\pi2}\)。"""]),
P("T114-7","ntu114","7",A,"t7",r"""\(S\) 為 \(z=\cos x\sin y\)（\(0\le x\le\frac\pi2,\ 0\le y\le\pi\)）的圖形，向上定向；\(\mathbf F=z\mathbf i+yz\mathbf k\)。(a) 參數化 \(S\) 並直接計算 \(\iint_S\operatorname{curl}\mathbf F\cdot d\mathbf S\)。(b) 把邊界 \(C\) 拆成可微參數曲線，直接計算 \(\int_C\mathbf F\cdot d\mathbf r\)，驗證 Stokes 定理。""",[
r"""(a) \(\operatorname{curl}\mathbf F=\nabla\times(z,0,yz)=\left(\frac{\partial(yz)}{\partial y}-0,\ \frac{\partial z}{\partial z}-\frac{\partial(yz)}{\partial x},\ 0-\frac{\partial z}{\partial y}\right)=(z,1,0)\)。""",
r"""參數化 \(\mathbf r(x,y)=(x,y,\cos x\sin y)\)。向上法向 \(\mathbf r_x\times\mathbf r_y=(-z_x,-z_y,1)=(\sin x\sin y,\ -\cos x\cos y,\ 1)\)。""",
r"""\(\operatorname{curl}\mathbf F\cdot\mathbf n=\cos x\sin x\sin^2y-\cos x\cos y\)。積分：\(\int_0^{\pi/2}\cos x\sin x\,dx\int_0^\pi\sin^2y\,dy-\int_0^{\pi/2}\cos x\,dx\int_0^\pi\cos y\,dy=\frac12\cdot\frac\pi2-1\cdot0=\boxed{\frac\pi4}\)。""",
r"""(b) 邊界在 \(xy\) 投影為矩形邊界逆時針。\(C_1\)：\(y=0\)；\(C_2\)：\(x=\frac\pi2\)；\(C_3\)：\(y=\pi\)。三段上 \(z=\cos x\sin y=0\)，所以 \(\mathbf F=\mathbf 0\)，積分 0。""",
r"""\(C_4\)：\(x=0\)，\(y\) 從 \(\pi\) 到 0，\(\mathbf r=(0,y,\sin y)\)，\(d\mathbf r=(0,1,\cos y)dy\)，\(\mathbf F\cdot d\mathbf r=yz\cos y\,dy=y\sin y\cos y\,dy\)。\(\int_\pi^0\frac y2\sin2y\,dy=-\frac12\int_0^\pi y\sin2y\,dy=-\frac12\cdot\left(-\frac\pi2\right)=\frac\pi4\)。與 (a) 相等，符合 Stokes 定理。"""]),
]
