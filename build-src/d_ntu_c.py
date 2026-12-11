# 台大轉學考 微積分(B) 111
from common import P
R,B,A="研究所程度","基礎","進階"
D=[
P("T111-1A","ntu111","A1(a)",R,"t1",r"""求 \(\displaystyle\lim_{x\to0}\frac{5\cot x+6\sin\frac1x}{7\csc x-8\sin\frac1x}\)。""",[
r"""分子分母同乘 \(\sin x\)（\(x\) 近 0 且不為 0）：\(\frac{5\cos x+6\sin x\sin\frac1x}{7-8\sin x\sin\frac1x}\)。""",
r"""\(|\sin x\sin\frac1x|\le|\sin x|\to0\)，由夾擠定理 \(\sin x\sin\frac1x\to0\)。極限 \(=\boxed{\frac57}\)。（不能用 L'Hôpital：\(\sin\frac1x\) 的導數振盪。）"""]),
P("T111-1B","ntu111","A1(b)",R,"t1",r"""求 \(\displaystyle\lim_{x\to0}\left(e^{2x}-2x-2x^2\right)^{1/x^3}\)。""",[
r"""\(e^{2x}=1+2x+2x^2+\frac43x^3+O(x^4)\)，底數 \(=1+\frac43x^3+O(x^4)\)。""",
r"""取對數：\(\frac{\ln(1+\frac43x^3+O(x^4))}{x^3}=\frac{\frac43x^3+O(x^4)}{x^3}\to\frac43\)（\(\ln(1+u)=u+O(u^2)\)）。答 \(\boxed{e^{4/3}}\)。"""]),
P("T111-1C","ntu111","A1(c)",A,"t1",r"""求 \(\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{kn+n^2}{(k^2+kn+n^2)^{3/2}}\)。""",[
r"""分子分母各除以 \(n^3\)：每項 \(=\frac1n\cdot\frac{\frac kn+1}{\left(\left(\frac kn\right)^2+\frac kn+1\right)^{3/2}}\)，是 \(h(x)=\frac{x+1}{(x^2+x+1)^{3/2}}\) 在 \([0,1]\) 的右端點黎曼和；\(h\) 連續，極限 \(=\int_0^1h\)。""",
r"""\(x+1=\frac12(2x+1)+\frac12\)。\(\int\frac{\frac12(2x+1)}{(x^2+x+1)^{3/2}}dx=-\frac1{\sqrt{x^2+x+1}}\)；\(\int\frac{\frac12\,dx}{((x+\frac12)^2+\frac34)^{3/2}}=\frac12\cdot\frac{x+\frac12}{\frac34\sqrt{x^2+x+1}}\)（公式 \(\int\frac{du}{(u^2+a^2)^{3/2}}=\frac u{a^2\sqrt{u^2+a^2}}\)）。""",
r"""合併：反導函數 \(\frac{2(x-1)}{3\sqrt{x^2+x+1}}\)。\(\int_0^1h=0-\left(-\frac23\right)=\boxed{\frac23}\)。數值驗證一致。"""]),
P("T111-2A","ntu111","A2(a)",R,"t3",r"""\(f(x,y)=(x+2)^{y+2}\)，求 \(\frac{d^2}{dt^2}f(t,t^2)\big|_{t=0}\)。""",[
r"""令 \(h(t)=f(t,t^2)=(t+2)^{t^2+2}\)，\(L=\ln h=(t^2+2)\ln(t+2)\)。""",
r"""\(L'=2t\ln(t+2)+\frac{t^2+2}{t+2}\)；\(L''=2\ln(t+2)+\frac{2t}{t+2}+\frac{2t(t+2)-(t^2+2)}{(t+2)^2}\)。""",
r"""在 \(t=0\)：\(h=4\)，\(L'=1\)，\(L''=2\ln2-\frac12\)。由 \(h'=hL'\)，\(h''=h'L'+hL''=h(L'^2+L'')\)：\(h''(0)=4\left(1+2\ln2-\frac12\right)=\boxed{2+8\ln2}\)。"""]),
P("T111-2B","ntu111","A2(b)",A,"t6",r"""\(g(x)=\dfrac1{\sqrt{x^2+2x+5}}\)，求 \(g^{(6)}(-1)\)。""",[
r"""令 \(u=x+1\)：\(g=(u^2+4)^{-1/2}=\frac12\left(1+\frac{u^2}4\right)^{-1/2}\)。二項式級數 \((1+w)^{-1/2}=\sum\binom{-1/2}kw^k\)（\(|w|<1\)）。""",
r"""\(u^6\) 項來自 \(k=3\)：\(\binom{-1/2}3=\frac{(-\frac12)(-\frac32)(-\frac52)}{6}=-\frac5{16}\)，係數 \(\frac12\cdot\left(-\frac5{16}\right)\cdot\frac1{4^3}=-\frac5{2048}\)。""",
r"""泰勒係數 \(=\frac{g^{(6)}(-1)}{6!}\)，所以 \(g^{(6)}(-1)=720\cdot\left(-\frac5{2048}\right)=\boxed{-\frac{225}{128}}\)。"""]),
P("T111-3","ntu111","A3",R,"t3",r"""\(f:(-\pi,\pi)\to\mathbb R\)，\(f(x)=\sin x+\frac{ax}{\sin x}\)（\(-\pi<x<0\)），\(f(x)=x^2+bx+5\)（\(0\le x<\pi\)）。若 \(f\) 在 \((-\pi,\pi)\) 可微，求 \((a,b)\)。""",[
r"""連續：左極限 \(\lim_{x\to0^-}\left(\sin x+a\frac x{\sin x}\right)=a\)，\(f(0)=5\)，所以 \(a=5\)。""",
r"""左導數：\(\lim_{h\to0^-}\frac{f(h)-5}h=\lim\left(\frac{\sin h}h+5\cdot\frac{\frac h{\sin h}-1}h\right)\)。\(\frac h{\sin h}-1=\frac{h-\sin h}{\sin h}\sim\frac{h^3/6}{h}=\frac{h^2}6\)，除以 \(h\) 後 \(\to0\)。所以左導數 \(=1\)。""",
r"""右導數 \(=(x^2+bx+5)'|_0=b\)。可微需相等：\(b=1\)。答 \(\boxed{(5,1)}\)。"""]),
P("T111-4","ntu111","A4",R,"t3",r"""參數曲線 \(x=2t^2+1\)、\(y=4t\)，\(P=(2p^2+1,4p)\)。使 \(P\) 點的法線通過 \((31,-24)\) 的最大 \(p\) 為何？""",[
r"""切向量 \((x'(p),y'(p))=(4p,4)\)。法線是「過 \(P\) 且與切向量垂直」的直線：\(4p(x-2p^2-1)+4(y-4p)=0\)。""",
r"""代 \((31,-24)\)：\(p(30-2p^2)-24-4p=0\Rightarrow p^3-13p+12=0\Rightarrow(p-1)(p-3)(p+4)=0\)。最大 \(\boxed{p=3}\)。"""]),
P("T111-5","ntu111","A5",R,"t7",r"""\(f(x,y,z)=\displaystyle\int_z^{x-y^2}\frac{e^{t^2}}{t^2+4}dt\)，求 \(f\) 在 \((1,1,0)\) 的線性化。""",[
r"""令 \(\varphi(t)=\frac{e^{t^2}}{t^2+4}\)，\(\varphi(0)=\frac14\)。在 \((1,1,0)\)：上限 \(x-y^2=0\)，下限 0，所以 \(f=0\)。""",
r"""FTC＋連鎖律：\(f_x=\varphi(x-y^2)\cdot1=\frac14\)；\(f_y=\varphi(x-y^2)\cdot(-2y)=-\frac12\)；\(f_z=-\varphi(z)=-\frac14\)（下限微分帶負號）。""",
r"""\(\boxed{L=\frac14(x-1)-\frac12(y-1)-\frac14z}\)。"""]),
P("T111-6A","ntu111","A6(a)",R,"t4",r"""求 \(\displaystyle\int_0^1x(\sin x+\sin^{-1}x)\,dx\)。""",[
r"""\(\int_0^1x\sin x\,dx=[-x\cos x+\sin x]_0^1=\sin1-\cos1\)。""",
r"""\(\int_0^1x\sin^{-1}x\,dx\)：分部（\(u=\sin^{-1}x\)，\(dv=x\,dx\)）\(=\frac{x^2}2\sin^{-1}x\Big|_0^1-\frac12\int_0^1\frac{x^2}{\sqrt{1-x^2}}dx=\frac\pi4-\frac12\cdot\frac\pi4=\frac\pi8\)（後者以 \(x=\sin\theta\) 得 \(\int_0^{\pi/2}\sin^2\theta=\frac\pi4\)）。""",
r"""答 \(\boxed{\sin1-\cos1+\frac\pi8}\)。"""]),
P("T111-6B","ntu111","A6(b)",R,"t5",r"""\(D\) 為曲線 \(y=(10x-x^2-21)^{1/4}\) 與 \(x\) 軸所圍區域，繞 \(x\) 軸旋轉的體積。""",[
r"""定義域：\(10x-x^2-21=-(x-3)(x-7)\ge0\iff3\le x\le7\)。圓盤法 \(V=\pi\int_3^7y^2dx=\pi\int_3^7\sqrt{4-(x-5)^2}dx\)。""",
r"""後者是半徑 2 的半圓面積 \(2\pi\)，所以 \(V=\boxed{2\pi^2}\)。"""]),
P("T111-7","ntu111","A7",R,"t7",r"""\(f(x,y)=2x^3-12xy+y^3+13\)。\(P=(p,q)\) 為 \(f\) 在方向 \(\mathbf i+\mathbf j\) 的變化率最小的點，求 \((p,q)\)。""",[
r"""\(f\) 可微，方向 \(\mathbf u=\frac{(1,1)}{\sqrt2}\)，\(D_{\mathbf u}f=\frac{f_x+f_y}{\sqrt2}\)。\(f_x=6x^2-12y\)，\(f_y=-12x+3y^2\)。""",
r"""\(f_x+f_y=6x^2-12x+3y^2-12y=6(x-1)^2+3(y-2)^2-18\)，在 \((1,2)\) 最小。答 \(\boxed{(1,2)}\)。"""]),
P("T111-8A","ntu111","A8(a)",R,"t7",r"""求 \(\displaystyle\int_1^e\int_{\ln x}^1\frac1{(e^y-y)^2}dy\,dx\)。""",[
r"""內層對 \(y\) 積不出來，<b>交換積分次序</b>。區域：\(1\le x\le e\)、\(\ln x\le y\le1\)，等價於 \(0\le y\le1\)、\(1\le x\le e^y\)。""",
r"""\(\int_0^1\frac{e^y-1}{(e^y-y)^2}dy\)；注意 \((e^y-y)'=e^y-1\)，所以 \(=\left[-\frac1{e^y-y}\right]_0^1=1-\frac1{e-1}=\boxed{\frac{e-2}{e-1}}\)。"""]),
P("T111-8B","ntu111","A8(b)",R,"t7",r"""\(R=\{1\le x^2+y^2\le4,\ x\ge0,\ 0\le y\le1\}\)，求 \(\displaystyle\iint_R\frac{xy}{x^2+y^2}dA\)。""",[
r"""\(y\le1\) 的限制讓極座標不方便，改用先 \(x\) 後 \(y\)：固定 \(y\in[0,1]\)，\(x\) 從 \(\sqrt{1-y^2}\) 到 \(\sqrt{4-y^2}\)。""",
r"""\(\int\frac{xy}{x^2+y^2}dx=\frac y2\ln(x^2+y^2)\)，代上下限：\(x^2+y^2\) 從 1 到 4，得 \(\frac y2\ln4=y\ln2\)。""",
r"""\(\int_0^1y\ln2\,dy=\boxed{\frac{\ln2}2}\)。"""]),
P("T111-9A","ntu111","A9(a)",R,"t7",r"""力場 \(\mathbf F=\sqrt{1+x^3}\,\mathbf i+xy\,\mathbf j\) 沿三角形 \((0,0),(1,0),(2,2)\) 逆時針移動一圈所作的功。""",[
r"""\(\sqrt{1+x^3}\) 對 \(x\) 積不出來，用 <b>Green 定理</b>：\(Q_x-P_y=y-0=y\)。""",
r"""\(\iint_Ty\,dA=\bar y\cdot|T|\)。三角形面積 \(\frac12|1\cdot2-0\cdot2|=1\)，形心 \(\bar y=\frac{0+0+2}3=\frac23\)。功 \(=\boxed{\frac23}\)。"""]),
P("T111-9B","ntu111","A9(b)",A,"t7",r"""\(S\) 為圓錐 \(z=\sqrt{2x^2+2y^2}\) 在平面 \(x+z=1\) 下方的部分，求 \(\iint_Sx\,dS\)。""",[
r"""\(z_x=\frac{2x}z\)，\(z_y=\frac{2y}z\)，\(z_x^2+z_y^2=\frac{4(x^2+y^2)}{2(x^2+y^2)}=2\)，\(dS=\sqrt3\,dA\)。""",
r"""投影：\(\sqrt{2(x^2+y^2)}\le1-x\)（需 \(x\le1\)）平方得 \(x^2+2x+2y^2\le1\)，即 \(\frac{(x+1)^2}2+y^2\le1\)：中心 \((-1,0)\)、半軸 \(\sqrt2,1\) 的橢圓，面積 \(\sqrt2\pi\)。""",
r"""\(\iint x\,dA=\bar x\cdot\text{面積}=-1\cdot\sqrt2\pi\)。所以 \(\iint_Sx\,dS=\boxed{-\sqrt6\,\pi}\)。"""]),
P("T111-9C","ntu111","A9(c)",A,"t7",r"""\(D\) 為向外定向的封閉曲面。\(\mathbf F=(x+2x^3z)\mathbf i-y(x^2+z^2)\mathbf j-(3x^2z^2+4y^2z)\mathbf k\)。在所有 \(D\) 中，通量的最大值為何？""",[
r"""<b>散度定理</b>：通量 \(=\iiint_E\operatorname{div}\mathbf F\,dV\)。\(\operatorname{div}\mathbf F=(1+6x^2z)-(x^2+z^2)-(6x^2z+4y^2)=1-x^2-4y^2-z^2\)。""",
r"""要最大化，\(E\) 應恰好包含 \(\operatorname{div}\ge0\) 的區域：橢球 \(x^2+4y^2+z^2\le1\)。""",
r"""令 \(y=\frac w2\)，\(dV=\frac12dx\,dw\,dz\)，化為單位球：\(\frac12\int_{\text{ball}}(1-\rho^2)dV=\frac12\cdot4\pi\int_0^1(\rho^2-\rho^4)d\rho=\frac12\cdot\frac{8\pi}{15}=\boxed{\frac{4\pi}{15}}\)。"""]),
P("T111-10","ntu111","A10",R,"t6",r"""使 \(\displaystyle\sum_{n\ge1}(-1)^n\tan\left(\frac1{\sqrt{n^p}}\right)\ln\left(1+\frac1{n^{2p}}\right)\) 條件收斂的最大 \(p\)。""",[
r"""\(p>0\) 時 \(a_n=\tan(n^{-p/2})\ln(1+n^{-2p})\sim n^{-p/2}\cdot n^{-2p}=n^{-5p/2}\)，且 \(a_n\) 遞減趨近 0。""",
r"""交錯級數審斂法：\(p>0\) 時收斂。絕對收斂 \(\iff\frac{5p}2>1\)（極限比較 p-級數）。條件收斂需「收斂但非絕對」：\(0<p\le\frac25\)。最大 \(\boxed{p=\frac25}\)。"""]),
P("T111-B1","ntu111","B1",A,"t7",r"""\(f(x,y)=\dfrac{x\sin(y^2)}{x^2+y^2}\)（\((x,y)\neq0\)），\(f(0,0)=0\)。(a) \(f\) 在原點是否連續？(b) 對單位向量 \(\mathbf u=a\mathbf i+b\mathbf j\)，求 \(D_{\mathbf u}f(0,0)\)。(c) 求 \(f\) 在原點變化最快的方向。""",[
r"""(a) 連續：\(|\sin(y^2)|\le y^2\)，所以 \(|f|\le\frac{|x|y^2}{x^2+y^2}\le|x|\to0=f(0,0)\)。""",
r"""(b) 定義：\(D_{\mathbf u}f=\lim_{t\to0}\frac{f(ta,tb)}t=\lim\frac{ta\sin(t^2b^2)}{t^2\cdot t}=a\lim\frac{\sin(t^2b^2)}{t^2}=ab^2\)（\(b=0\) 時也成立）。""",
r"""(c) \(f\) 在原點<b>不可微</b>（\(\nabla f(0,0)=(0,0)\)，若可微方向導數應全為 0，但 \(ab^2\ne0\)），所以不能用「梯度方向」，要直接最大化 \(|ab^2|\)，\(a^2+b^2=1\)：\(\phi(a)=a(1-a^2)\)，\(\phi'=1-3a^2=0\Rightarrow a=\pm\frac1{\sqrt3}\)，\(b^2=\frac23\)。""",
r"""增加最快：\(\mathbf u=\left(\frac1{\sqrt3},\pm\sqrt{\frac23}\right)\)，變化率 \(\frac2{3\sqrt3}\)；減少最快：\(\left(-\frac1{\sqrt3},\pm\sqrt{\frac23}\right)\)。"""]),
]
