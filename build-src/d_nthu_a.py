# 清華 107–110
from common import P
D = []
G = "研究所程度"
# ---------- 107 ----------
D += [
P("N107-1","nthu107","1",G,"t1",r"""(10%) 求極限 (limit)：\[\lim_{x\to0^+} x^{\sin x}.\]""",[
r"""對 \(x>0\)，\(x^{\sin x}=e^{\sin x\,\ln x}\)。只要求出指數的極限，再用 \(e^t\) 的連續性。""",
r"""\(\sin x\ln x=\dfrac{\sin x}{x}\cdot(x\ln x)\)。已知 \(\lim_{x\to0}\frac{\sin x}{x}=1\)；而 \(\lim_{x\to0^+}x\ln x=\lim\frac{\ln x}{1/x}\) 為 \(\frac{-\infty}{\infty}\) 型，由 L'Hôpital 法則 \(=\lim\frac{1/x}{-1/x^2}=\lim(-x)=0\)。""",
r"""所以指數 \(\to1\cdot0=0\)，原式 \(=e^0=\boxed{1}\)。"""]),
P("N107-2","nthu107","2",G,"t2",r"""(10%) 給定函數 \(f(x)=\frac15x^5-x^4+2x^3-2x^2+5x-3\)。(A) 證明存在一實數 \(c\) 滿足 \(f(c)=0\)。(B) 試問該實數 \(c\) 是否唯一？""",[
r"""(A) \(f\) 是多項式，在 \(\mathbb R\) 上連續。\(f(0)=-3<0\)，\(f(1)=\frac15-1+2-2+5-3=\frac65>0\)。由<b>中間值定理</b>，存在 \(c\in(0,1)\) 使 \(f(c)=0\)。""",
r"""(B) 唯一。\(f'(x)=x^4-4x^3+6x^2-4x+5=(x-1)^4+4\ge4>0\)（展開 \((x-1)^4=x^4-4x^3+6x^2-4x+1\)）。""",
r"""\(f'>0\) 處處成立，由<b>均值定理</b>，若 \(a<b\) 則 \(f(b)-f(a)=f'(\xi)(b-a)>0\)，所以 \(f\) 嚴格遞增，最多一個零點。結合 (A)，零點恰好一個。"""]),
P("N107-3","nthu107","3",G,"t3",r"""(10%) 給定函數 \[f(x)=\frac{x^{3/2}(x-4)^2}{\sqrt{x^2+9}}.\] 求二階導數 \(f''(4)\)。""",[
r"""硬算商的二階導數很繁。改寫成 \(f(x)=(x-4)^2g(x)\)，其中 \(g(x)=\dfrac{x^{3/2}}{\sqrt{x^2+9}}\)，\(g\) 在 \(x>0\) 二次可微。""",
r"""乘積法則（Leibniz 公式）：\[f''=2g+2\cdot2(x-4)g'+(x-4)^2g''.\]""",
r"""代入 \(x=4\)，後兩項都含 \((x-4)\) 因子而為 0：\(f''(4)=2g(4)=2\cdot\dfrac{8}{5}=\boxed{\dfrac{16}{5}}\)（\(4^{3/2}=8\)，\(\sqrt{25}=5\)）。數值微分檢驗得 3.2。"""]),
P("N107-4","nthu107","4",G,"t5",r"""(10%) 令 \(R\) 為曲線 \(y=\sqrt x\) 與 \(x\) 軸在 \([0,1]\) 區間所圍成的平面區域。求 \(R\) 繞著直線 \(x=-1\) 旋轉所形成之旋轉體的體積。""",[
r"""繞鉛直線用<b>圓柱殼法</b>：在 \(x\) 處的薄片到旋轉軸 \(x=-1\) 的距離為 \(x+1\)，高為 \(\sqrt x\)。""",
r"""\[V=2\pi\int_0^1(x+1)\sqrt x\,dx=2\pi\left[\tfrac25x^{5/2}+\tfrac23x^{3/2}\right]_0^1=2\pi\cdot\tfrac{16}{15}=\boxed{\tfrac{32\pi}{15}}.\]"""]),
P("N107-5","nthu107","5",G,"t3",r"""(10%) 函數 \(f:(0,\frac\pi2)\to(\frac12,1)\) 定義如下：\(f(x)=\dfrac{1}{1+\sin^2x}\)。(A) 請寫出 \(f\) 的反函數 \(f^{-1}(x)\)。(B) \(f^{-1}(x)\) 在點 \(x=\frac23\) 是否可微分？若是，請求出 \((f^{-1})'(\frac23)\)。""",[
r"""(A) 在 \((0,\frac\pi2)\) 上 \(\sin x\) 嚴格遞增且為正，所以 \(f\) 嚴格遞減、為一對一，值域 \((\frac12,1)\)。令 \(y=f(x)\)：\(\sin^2x=\frac1y-1=\frac{1-y}{y}\)，\(\sin x=\sqrt{\frac{1-y}{y}}\)（取正根），\[f^{-1}(x)=\arcsin\sqrt{\frac{1-x}{x}},\quad x\in(\tfrac12,1).\]""",
r"""(B) \(f(x_0)=\frac23\iff\sin^2x_0=\frac12\iff x_0=\frac\pi4\)。\(f'(x)=-\dfrac{2\sin x\cos x}{(1+\sin^2x)^2}=-\dfrac{\sin2x}{(1+\sin^2x)^2}\)，\(f'(\frac\pi4)=-\dfrac{1}{(3/2)^2}=-\dfrac49\ne0\)。""",
r"""由<b>反函數定理</b>（\(f\) 連續、嚴格單調、在 \(x_0\) 可微且 \(f'(x_0)\neq0\)），\(f^{-1}\) 在 \(\frac23\) 可微，且 \((f^{-1})'(\tfrac23)=\dfrac1{f'(\pi/4)}=\boxed{-\dfrac94}\)。"""]),
P("N107-6","nthu107","6",G,"t4",r"""(10%) 求不定積分 \[\int\frac{1}{(1+y^2)^3}\,dy.\]""",[
r"""三角代換 \(y=\tan\theta\)，\(\theta\in(-\frac\pi2,\frac\pi2)\)，\(dy=\sec^2\theta\,d\theta\)，\(1+y^2=\sec^2\theta\)：\[\int\frac{\sec^2\theta}{\sec^6\theta}d\theta=\int\cos^4\theta\,d\theta.\]""",
r"""降冪：\(\cos^4\theta=\left(\frac{1+\cos2\theta}2\right)^2=\frac38+\frac12\cos2\theta+\frac18\cos4\theta\)，所以 \(\int\cos^4\theta\,d\theta=\frac38\theta+\frac14\sin2\theta+\frac1{32}\sin4\theta+C\)。""",
r"""換回 \(y\)：\(\sin2\theta=\frac{2y}{1+y^2}\)，\(\cos2\theta=\frac{1-y^2}{1+y^2}\)，\(\sin4\theta=2\sin2\theta\cos2\theta=\frac{4y(1-y^2)}{(1+y^2)^2}\)。整理：""",
r"""\[\int\frac{dy}{(1+y^2)^3}=\frac38\arctan y+\frac{3y^3+5y}{8(1+y^2)^2}+C.\] 數值微分檢驗與被積函數一致。"""]),
P("N107-7","nthu107","7",G,"t6",r"""(10%) 假設 \(p\) 為一實數且 \(p>1\)，判斷下列級數是否收斂。請說明原因。\[\sum_{n=1}^\infty\frac{\ln n}{n^p}.\]""",[
r"""收斂。取 \(q=\frac{1+p}{2}\)，則 \(1<q<p\)，令 \(\varepsilon=p-q>0\)。""",
r"""因 \(\lim_{n\to\infty}\frac{\ln n}{n^\varepsilon}=0\)（L'Hôpital：\(\frac{1/x}{\varepsilon x^{\varepsilon-1}}=\frac{1}{\varepsilon x^\varepsilon}\to0\)），存在 \(N\) 使 \(n\ge N\) 時 \(\ln n\le n^\varepsilon\)。""",
r"""於是 \(0\le\frac{\ln n}{n^p}\le\frac{n^\varepsilon}{n^p}=\frac1{n^q}\)（\(n\ge N\)），而 \(\sum\frac1{n^q}\) 是 \(q>1\) 的 p-級數，收斂。由<b>比較審斂法</b>，原級數收斂。（也可用積分審斂法。）"""]),
P("N107-8","nthu107","8",G,"t7",r"""(10%) 給定二變數函數 \[f(x,y)=\frac{x^4+\sin^2(2y)}{x^4+y^2},\quad(x,y)\neq(0,0).\] 試問極限 \(\lim_{(x,y)\to(0,0)}f(x,y)\) 是否存在？""",[
r"""若二元極限存在為 \(L\)，則沿任何趨近 \((0,0)\) 的路徑，極限都必須等於 \(L\)。""",
r"""沿 \(y=0\)（\(x\ne0\)）：\(f(x,0)=\frac{x^4}{x^4}=1\to1\)。""",
r"""沿 \(x=0\)（\(y\ne0\)）：\(f(0,y)=\frac{\sin^2(2y)}{y^2}=4\left(\frac{\sin2y}{2y}\right)^2\to4\)。""",
r"""兩路徑極限不同，所以<b>極限不存在</b>。"""]),
P("N107-9","nthu107","9",G,"t7",r"""(10%) 求二變數函數 \[f(x,y)=x^2-xy-\tfrac34y^2+\tfrac13y^3+\tfrac14y^4\] 的相對極值 (relative extrema)。""",[
r"""\(f_x=2x-y\)，\(f_y=-x-\frac32y+y^2+y^3\)。由 \(f_x=0\) 得 \(x=\frac y2\)，代入 \(f_y=0\)：\(-\frac y2-\frac32y+y^2+y^3=y^3+y^2-2y=y(y+2)(y-1)=0\)。""",
r"""臨界點：\((0,0)\)、\((\frac12,1)\)、\((-1,-2)\)。""",
r"""二階：\(f_{xx}=2\)，\(f_{xy}=-1\)，\(f_{yy}=-\frac32+2y+3y^2\)，判別式 \(D=f_{xx}f_{yy}-f_{xy}^2=2f_{yy}-1\)。""",
r"""\((0,0)\)：\(f_{yy}=-\frac32\)，\(D=-4<0\) ⇒ 鞍點。<br>\((\frac12,1)\)：\(f_{yy}=\frac72\)，\(D=6>0\)，\(f_{xx}>0\) ⇒ 相對極小，\(f=\frac14-\frac12-\frac34+\frac13+\frac14=-\frac5{12}\)。<br>\((-1,-2)\)：\(f_{yy}=\frac{13}2\)，\(D=12>0\)，\(f_{xx}>0\) ⇒ 相對極小，\(f=1-2-3-\frac83+4=-\frac83\)。""",
r"""結論（<b>二階偏導判別法</b>）：相對極小值 \(-\frac5{12}\)（於 \((\frac12,1)\)）與 \(-\frac83\)（於 \((-1,-2)\)）；無相對極大；\((0,0)\) 為鞍點。"""]),
P("N107-10A","nthu107","10(A)",G,"t7",r"""(10%) 求下列二重積分值：(A) \[\iint_R\frac{\sin(y^3\cos x)}{\sqrt{1+x^2+y^4}}\,dA,\quad R=[-2,1]\times[-3,3].\]""",[
r"""被積函數 \(h(x,y)\) 在 \(R\) 上連續，可用 <b>Fubini 定理</b> 先對 \(y\) 積分。""",
r"""對固定 \(x\)，\(h(x,-y)=\frac{\sin(-y^3\cos x)}{\sqrt{1+x^2+y^4}}=-h(x,y)\)，是 \(y\) 的奇函數；積分區間 \([-3,3]\) 對稱，所以 \(\int_{-3}^3h(x,y)\,dy=0\)。""",
r"""因此 \(\iint_Rh\,dA=\int_{-2}^1 0\,dx=\boxed0\)。（\(x\) 方向區間不對稱沒關係，關鍵是先對 \(y\) 積。）"""]),
P("N107-10B","nthu107","10(B)",G,"t7",r"""(B) \[\iint_\Omega e^{x^2+y^2}\,dA,\] 其中 \(\Omega\) 是單位圓 \(x^2+y^2=1\) 在 \(xy\)-平面第一象限所圍成的平面區域。""",[
r"""極座標：\(\Omega=\{0\le r\le1,\ 0\le\theta\le\frac\pi2\}\)，\(dA=r\,dr\,d\theta\)：\[\int_0^{\pi/2}\!\!\int_0^1e^{r^2}r\,dr\,d\theta=\frac\pi2\cdot\left[\frac{e^{r^2}}2\right]_0^1=\boxed{\frac{\pi(e-1)}4}.\]"""]),
]
# ---------- 108 ----------
D += [
P("N108-1","nthu108","1",G,"t1",r"""(10%) 求極限 (limit)：\[\lim_{n\to\infty}\frac{\sin 1}{\cos\frac1{2^n}\cdot\cos\frac1{2^{n-1}}\cdots\cos\frac12}.\]""",[
r"""關鍵恆等式：\(\sin2t=2\sin t\cos t\)。令 \(P_n=\prod_{k=1}^n\cos\frac1{2^k}\)。""",
r"""\(2^n\sin\frac1{2^n}\cdot P_n\)：反覆用 \(2\sin\frac1{2^k}\cos\frac1{2^k}=\sin\frac1{2^{k-1}}\)，由 \(k=n\) 往下乘到 \(k=1\)，得 \(2^n\sin\frac1{2^n}P_n=\sin1\)（可用數學歸納法嚴格證明）。""",
r"""所以原式 \(=\dfrac{\sin1}{P_n}=2^n\sin\dfrac1{2^n}=\dfrac{\sin(1/2^n)}{1/2^n}\to\boxed1\)（\(\lim_{t\to0}\frac{\sin t}t=1\)）。"""]),
P("N108-2","nthu108","2",G,"t3",r"""(10%) 給定函數 \(f(x)=\sqrt[3]x\)，\(x>0\)。(A) (5%) 利用差商 (difference quotient) 取極限的方式求一階導數 \(f'(2)\)。(B) (5%) 求通過 \(y=f(x)\) 函數圖形上點 \((2,\sqrt[3]2)\) 的切線方程式。""",[
r"""(A) 令 \(a=\sqrt[3]{2+h}\)，\(b=\sqrt[3]2\)。用 \(a^3-b^3=(a-b)(a^2+ab+b^2)\)：\[\frac{f(2+h)-f(2)}h=\frac{a-b}{a^3-b^3}=\frac1{a^2+ab+b^2}.\]""",
r"""\(h\to0\) 時 \(a\to b\)（立方根連續），所以 \(f'(2)=\dfrac1{3b^2}=\dfrac1{3\sqrt[3]4}=\dfrac{\sqrt[3]2}{6}\)。""",
r"""(B) 切線：\(y=\sqrt[3]2+\dfrac{1}{3\sqrt[3]4}(x-2)\)，即 \(y=\dfrac{\sqrt[3]2}{6}x+\dfrac{2\sqrt[3]2}{3}\)。（驗算：\(\frac{\sqrt[3]2}6\cdot2+\frac{2\sqrt[3]2}3=\sqrt[3]2\)。）"""]),
P("N108-3A","nthu108","3(A)",G,"t3",r"""(15%) 假設 \([a,b]\) 為一封閉、有界的區間，而 \(f,g:[a,b]\to\mathbb R\) 為連續函數滿足 \(g(a)\ne g(b)\) 且 \(f,g\) 在 \((a,b)\) 可微分並滿足 \(g'(x)\ne0\)，\(\forall x\in(a,b)\)。(A) (8%) 利用均值定理證明存在一實數 \(c\in(a,b)\) 滿足 \[\frac{f(b)-f(a)}{g(b)-g(a)}=\frac{f'(c)}{g'(c)}.\]""",[
r"""令 \(K=\dfrac{f(b)-f(a)}{g(b)-g(a)}\)（分母不為 0），定義 \(h(x)=f(x)-Kg(x)\)。""",
r"""\(h\) 在 \([a,b]\) 連續、在 \((a,b)\) 可微，且 \(h(b)-h(a)=f(b)-f(a)-K(g(b)-g(a))=0\)。""",
r"""由均值定理（此時即 Rolle 定理），存在 \(c\in(a,b)\) 使 \(h'(c)=0\)，即 \(f'(c)=Kg'(c)\)。因 \(g'(c)\ne0\)，兩邊除以 \(g'(c)\) 得 \(\frac{f'(c)}{g'(c)}=K\)。得證（這就是 <b>Cauchy 均值定理</b>）。"""]),
P("N108-3B","nthu108","3(B)",G,"t3",r"""(B) (7%) 令 \(f(x)=e^x\)，\(g(x)=\ln x\)。利用 (A) 小題證明下列不等式成立：\[e\le\frac{e^{\sqrt3}-e}{\ln\sqrt3}\le\sqrt3\,e^{\sqrt3}.\]""",[
r"""在 \([1,\sqrt3]\) 上：\(f,g\) 連續可微，\(g'(x)=\frac1x\ne0\)，\(g(1)=0\ne\ln\sqrt3\)，(A) 的條件都成立。""",
r"""存在 \(c\in(1,\sqrt3)\)：\(\dfrac{e^{\sqrt3}-e}{\ln\sqrt3-0}=\dfrac{e^c}{1/c}=ce^c\)。""",
r"""\(\varphi(t)=te^t\) 在 \(t>0\) 嚴格遞增（\(\varphi'=(1+t)e^t>0\)），所以 \(\varphi(1)<\varphi(c)<\varphi(\sqrt3)\)，即 \(e<ce^c<\sqrt3e^{\sqrt3}\)，不等式成立（而且是嚴格不等式）。"""]),
P("N108-4","nthu108","4",G,"t4",r"""(10%) 求不定積分 \(\displaystyle\int\csc^3\theta\,d\theta\)。""",[
r"""分部積分：\(u=\csc\theta\)，\(dv=\csc^2\theta\,d\theta\)，則 \(du=-\csc\theta\cot\theta\,d\theta\)，\(v=-\cot\theta\)。""",
r"""\[I=-\csc\theta\cot\theta-\int\csc\theta\cot^2\theta\,d\theta=-\csc\theta\cot\theta-\int\csc\theta(\csc^2\theta-1)\,d\theta=-\csc\theta\cot\theta-I+\int\csc\theta\,d\theta.\]""",
r"""而 \(\int\csc\theta\,d\theta=\ln|\csc\theta-\cot\theta|+C\)（微分驗證：\(\frac{-\csc\theta\cot\theta+\csc^2\theta}{\csc\theta-\cot\theta}=\csc\theta\)）。移項：""",
r"""\[\int\csc^3\theta\,d\theta=-\tfrac12\csc\theta\cot\theta+\tfrac12\ln|\csc\theta-\cot\theta|+C.\] 數值微分檢驗一致。"""]),
P("N108-5","nthu108","5",G,"t5",r"""(10%) 求下列曲線的弧長 (arc length)：\(y=e^x\)，\(0\le x\le1\)。""",[
r"""\(L=\int_0^1\sqrt{1+e^{2x}}\,dx\)。令 \(u=\sqrt{1+e^{2x}}\)，則 \(u^2=1+e^{2x}\)，\(2u\,du=2e^{2x}dx\)，\(dx=\dfrac{u\,du}{u^2-1}\)。""",
r"""\[\int u\cdot\frac{u}{u^2-1}du=\int\left(1+\frac1{u^2-1}\right)du=u+\frac12\ln\frac{u-1}{u+1}+C.\]""",
r"""上下限 \(u(0)=\sqrt2\)，\(u(1)=\sqrt{1+e^2}\)：\[L=\sqrt{1+e^2}-\sqrt2+\frac12\ln\frac{\sqrt{1+e^2}-1}{\sqrt{1+e^2}+1}-\frac12\ln\frac{\sqrt2-1}{\sqrt2+1}\approx2.0035.\] 數值積分驗證一致。"""]),
P("N108-6","nthu108","6",G,"t5",r"""(10%) 求下列初始值問題 (initial-value problem) 的解：\[\frac{dy}{dx}-\frac yx=\ln x,\quad y(1)=3.\]""",[
r"""這是一階線性方程，在 \(x>0\) 上考慮（初值在 \(x=1\)，且 \(\ln x\) 只在 \(x>0\) 有定義）。積分因子 \(\mu=e^{\int-1/x\,dx}=\frac1x\)。""",
r"""\(\left(\frac yx\right)'=\frac{y'}x-\frac y{x^2}=\frac1x\left(y'-\frac yx\right)=\frac{\ln x}x\)。積分：\(\frac yx=\frac{(\ln x)^2}2+C\)。""",
r"""\(y(1)=3\Rightarrow C=3\)。所以 \(\boxed{y=x\left(\tfrac12(\ln x)^2+3\right)}\)，\(x>0\)。由上式推導過程，解唯一。"""]),
P("N108-7","nthu108","7",G,"t6",r"""(10%) 判斷下列數列是否收斂？\[a_n=\sqrt[n]{2018^n+2019^n}.\]""",[
r"""夾擠：\(2019^n\le2018^n+2019^n\le2\cdot2019^n\)，開 \(n\) 次方：\(2019\le a_n\le2^{1/n}\cdot2019\)。""",
r"""\(2^{1/n}=e^{(\ln2)/n}\to1\)，由<b>夾擠定理</b>，\(a_n\to\boxed{2019}\)，數列收斂。"""]),
P("N108-8A","nthu108","8(A)",G,"t7",r"""(10%) 令 \(\vec a=(2,1,-1)\)，\(\vec b=(3,1,4)\)，\(\vec c=(1,2,5)\) 與 \(\vec d=(1,-3,1)\) 為空間中的向量。(A) (5%) 求向量 \(\vec c\) 與 \(\vec d\) 的夾角。""",[
r"""\(\vec c\cdot\vec d=1-6+5=0\)，所以 \(\cos\theta=0\)，\(\theta=\boxed{\frac\pi2}\)（兩向量垂直）。"""]),
P("N108-8B","nthu108","8(B)",G,"t7",r"""(B) (5%) 求 \(\vec a,\vec b\) 與 \(\vec c\) 三向量所展成的平行六面體之體積。""",[
r"""體積 \(=|\vec a\cdot(\vec b\times\vec c)|\)（純量三重積的絕對值）。""",
r"""\(\vec b\times\vec c=(1\cdot5-4\cdot2,\ 4\cdot1-3\cdot5,\ 3\cdot2-1\cdot1)=(-3,-11,5)\)。""",
r"""\(\vec a\cdot(\vec b\times\vec c)=-6-11-5=-22\)，體積 \(=\boxed{22}\)。"""]),
P("N108-9A","nthu108","9(A)",G,"t7",r"""(A) (10%) 令 \(D\) 為 \(xy\)-平面中 \((0,0),(1,0)\) 與 \((1,1)\) 三點所圍成之三角形區域。求下列二重積分值：\[\iint_De^{x^2}dA.\]""",[
r"""\(e^{x^2}\) 沒有初等反導函數，所以必須<b>先對 \(y\) 積分</b>。\(D=\{0\le x\le1,\ 0\le y\le x\}\)。""",
r"""\[\int_0^1\!\!\int_0^xe^{x^2}dy\,dx=\int_0^1xe^{x^2}dx=\left[\tfrac12e^{x^2}\right]_0^1=\boxed{\tfrac{e-1}2}.\]"""]),
P("N108-9B","nthu108","9(B)",G,"t7",r"""(B) (5%) 令 \(\Omega=[0,1]\times[0,\pi]\times[2,3]\)。求下列三重積分值：\[\iiint_\Omega ze^x\sin y\,dV.\]""",[
r"""長方體上被積函數可分離，由 Fubini 定理拆成三個一維積分的乘積：""",
r"""\[\int_0^1e^xdx\cdot\int_0^\pi\sin y\,dy\cdot\int_2^3z\,dz=(e-1)\cdot2\cdot\tfrac52=\boxed{5(e-1)}.\]"""]),
]
# ---------- 109 ----------
D += [
P("N109-1","nthu109","1",G,"t1",r"""(10%) 求極限 (limit)：\[\lim_{x\to0}\left(\frac1x\int_0^x(\cos t)^{2020}dt\right).\]""",[
r"""令 \(F(x)=\int_0^x(\cos t)^{2020}dt\)。被積函數連續，由<b>微積分基本定理</b> \(F'(x)=(\cos x)^{2020}\)，且 \(F(0)=0\)。""",
r"""所求 \(=\lim_{x\to0}\frac{F(x)-F(0)}{x-0}=F'(0)=(\cos0)^{2020}=\boxed1\)。"""]),
P("N109-2","nthu109","2",G,"t3",r"""(10%) 給定函數 \(f(x)=x^{1/x}\)，\(x>0\)。(A) (5%) 求一階導函數 \(f'(x)\)。(B) (5%) 請求出 \(f(x)\) 的最大值 (absolute maximum)。""",[
r"""(A) \(\ln f=\frac{\ln x}x\)，兩邊微分：\(\frac{f'}f=\frac{1-\ln x}{x^2}\)，所以 \(f'(x)=x^{1/x}\cdot\dfrac{1-\ln x}{x^2}\)。""",
r"""(B) \(x^{1/x}>0\)、\(x^2>0\)，所以 \(f'\) 與 \(1-\ln x\) 同號：\(0<x<e\) 時 \(f'>0\)，\(x>e\) 時 \(f'<0\)。由均值定理，\(f\) 在 \((0,e]\) 遞增、\([e,\infty)\) 遞減，所以 \(x=e\) 是全域最大點。""",
r"""最大值 \(f(e)=\boxed{e^{1/e}}\approx1.4447\)。"""]),
P("N109-3","nthu109","3",G,"t5",r"""(10%) 令 \(\Omega_1\) 為曲線 \(y=\frac1x\) 與 \(x\)-軸在 \([1,5]\) 閉區間所圍成之平面區域；\(\Omega_2\) 為曲線 \(y=e^x\) 與 \(x\)-軸在 \([0,b]\) 閉區間所圍成之平面區域。試求正數 \(b\) 使得 \(\Omega_1\) 與 \(\Omega_2\) 有相同面積。""",[
r"""\(|\Omega_1|=\int_1^5\frac{dx}x=\ln5\)；\(|\Omega_2|=\int_0^be^xdx=e^b-1\)。""",
r"""\(e^b-1=\ln5\Rightarrow b=\boxed{\ln(1+\ln5)}\approx0.9587\)，確實為正。"""]),
P("N109-4","nthu109","4",G,"t3",r"""(10%) 假設 \(f\) 在 \([0,3]\) 閉區間為一連續函數且在 \((0,3)\) 開區間為可微分；並且已知 \(f\) 在 \([1,2]\) 閉區間有最大值 1、最小值 \(-1\)。令函數 \(F:[0,3]\to\mathbb R\) 定義如下：\(F(x)=\int_0^x[f^2(t)+1]\,dt\)。(A) (5%) 試說明函數 \(F\) 有反函數 \(F^{-1}\)。(B) (5%) 請求出 \((F^{-1})'\) 在 \([F(1),F(2)]\) 閉區間內之最大與最小值。""",[
r"""(A) \(f^2+1\) 連續，由微積分基本定理 \(F\) 在 \([0,3]\) 可微且 \(F'(x)=f(x)^2+1\ge1>0\)。由均值定理 \(F\) 嚴格遞增，所以一對一，有反函數 \(F^{-1}:[F(0),F(3)]\to[0,3]\)。""",
r"""(B) 對 \(y\in[F(1),F(2)]\)，記 \(y=F(x)\)，\(x\in[1,2]\)。由反函數定理（\(F'\ne0\)）：\((F^{-1})'(y)=\dfrac1{F'(x)}=\dfrac1{1+f(x)^2}\)。""",
r"""在 \([1,2]\) 上 \(-1\le f\le1\)，所以 \(0\le f^2\le1\)；\(f\) 取到 \(\pm1\)，故 \(f^2\) 取到 1；又 \(f\) 連續且取到 \(-1\) 與 1，由中間值定理也取到 0，故 \(f^2\) 取到 0。""",
r"""因此 \((F^{-1})'\) 的最大值為 \(\frac1{1+0}=\boxed1\)，最小值為 \(\frac1{1+1}=\boxed{\frac12}\)。"""]),
P("N109-5","nthu109","5",G,"t4",r"""(10%) 求不定積分 \(\displaystyle\int\sin(\ln x)\,dx\)。""",[
r"""令 \(I=\int\sin(\ln x)dx\)，\(J=\int\cos(\ln x)dx\)（\(x>0\)）。分部積分（\(u=\sin\ln x\)，\(dv=dx\)）：\(I=x\sin(\ln x)-\int x\cos(\ln x)\frac1xdx=x\sin(\ln x)-J\)。""",
r"""同理 \(J=x\cos(\ln x)+I\)。代入：\(I=x\sin(\ln x)-x\cos(\ln x)-I\)。""",
r"""\[\int\sin(\ln x)dx=\frac x2\big(\sin(\ln x)-\cos(\ln x)\big)+C.\] 驗算：微分得 \(\frac12(\sin\ln x-\cos\ln x)+\frac12(\cos\ln x+\sin\ln x)=\sin\ln x\)。"""]),
P("N109-6","nthu109","6",G,"t5",r"""(10%) 假設 \(K>0\) 為一常數，求下列初始值問題 (initial-value problem) 的解：\[\frac{dy}{dt}=Ky(M-y),\quad y(0)=1.\]""",[
r"""題目未說明 \(M\)；這是 logistic 模型，\(M\) 為常數（承載量），以下設 \(M>0\)（\(M=0\) 另行處理於最後）。""",
r"""\(y(0)=1\neq0\)，在解存在的區間上若 \(y\neq0\)，令 \(u=1/y\)：\(u'=-\frac{y'}{y^2}=-\frac{K(M-y)}{y}=-KMu+K\)。這是一階線性方程：\((ue^{KMt})'=Ke^{KMt}\)。""",
r"""積分並用 \(u(0)=1\)：\(u(t)=\frac1M+\left(1-\frac1M\right)e^{-KMt}\)。所以 \[y(t)=\frac{M}{1+(M-1)e^{-KMt}}.\]""",
r"""檢查：\(t\ge0\) 時 \(0<e^{-KMt}\le1\)，所以分母 \(\ge\min(1,M)>0\)，解在 \([0,\infty)\) 有定義，且 \(t\to\infty\) 時 \(y\to M\)。\(M=1\) 時 \(y\equiv1\)（平衡解）。若 \(M=0\)，方程為 \(y'=-Ky^2\)，解為 \(y=\frac1{1+Kt}\)。數值解驗證（\(K=2,M=3\)）一致。"""]),
P("N109-7","nthu109","7",G,"t6",r"""(10%) 假設數列 \(\{a_n\}_{n\in\mathbb N}\) 滿足 \(\lim_{n\to\infty}a_n=0\)。令 \(M_n=\frac1n(a_1+a_2+\cdots+a_n)\)。試問數列 \(\{M_n\}\) 是否收斂？""",[
r"""收斂，且 \(M_n\to0\)（Cesàro 平均）。用 \(\varepsilon\)-\(N\) 定義證明。""",
r"""給定 \(\varepsilon>0\)，取 \(N\) 使 \(n>N\) 時 \(|a_n|<\varepsilon/2\)。令 \(S=|a_1|+\cdots+|a_N|\)（固定數）。""",
r"""對 \(n>N\)：\(|M_n|\le\frac Sn+\frac1n\sum_{k=N+1}^n|a_k|\le\frac Sn+\frac{n-N}n\cdot\frac\varepsilon2<\frac Sn+\frac\varepsilon2\)。""",
r"""再取 \(N'>N\) 使 \(n>N'\) 時 \(\frac Sn<\frac\varepsilon2\)，則 \(|M_n|<\varepsilon\)。所以 \(\lim M_n=0\)。"""]),
P("N109-8","nthu109","8",G,"t7",r"""(15%) 假設一個長方體其六個面的表面積總和為固定常數 \(S\)（\(S>0\)），試求其長、寬、高使該長方體之體積有最大值。""",[
r"""長寬高 \(a,b,c>0\)，限制 \(2(ab+bc+ca)=S\)，求 \(V=abc\) 最大。""",
r"""<b>拉格朗日乘數法</b>：\(\nabla(abc)=\lambda\nabla(ab+bc+ca)\)：\(bc=\lambda(b+c)\)，\(ac=\lambda(a+c)\)，\(ab=\lambda(a+b)\)。第一式乘 \(a\)、第二式乘 \(b\)：\(abc=\lambda(ab+ac)=\lambda(ab+bc)\Rightarrow\lambda c(a-b)=0\)，\(\lambda\ne0\)（因 \(bc>0\)），\(c>0\)，所以 \(a=b\)；同理 \(b=c\)。""",
r"""\(6a^2=S\Rightarrow a=b=c=\sqrt{S/6}\)，\(V=(S/6)^{3/2}\)。""",
r"""確認是最大值（算幾不等式）：\(\frac S2=ab+bc+ca\ge3\sqrt[3]{a^2b^2c^2}\)，所以 \(abc\le(S/6)^{3/2}\)，等號成立若且唯若 \(ab=bc=ca\)，即正立方體。答：長＝寬＝高＝\(\sqrt{S/6}\)。"""]),
P("N109-9","nthu109","9",G,"t7",r"""(8%) 給定三維空間中的一個四面體如下：\[T=\{(x,y,z)\in\mathbb R^3:0\le x\le2,\ 0\le y\le2-x,\ 0\le z\le2-x-y\}.\] 請計算此四面體 \(T\) 的體積。""",[
r"""\[V=\int_0^2\!\!\int_0^{2-x}(2-x-y)\,dy\,dx=\int_0^2\frac{(2-x)^2}2dx=\left[-\frac{(2-x)^3}6\right]_0^2=\boxed{\frac43}.\]""",
r"""驗算：直角四面體三股長都是 2，體積 \(\frac16\cdot2^3=\frac43\)。"""]),
P("N109-10","nthu109","10",G,"t7",r"""(7%) 計算下列線積分：\(\displaystyle\int_Cy\,dx+x\,dy\)，其中 \(C\) 是連接點 \((1,0)\) 至點 \((0,1)\) 的線段。""",[
r"""\(\vec F=(y,x)=\nabla(xy)\)，保守場。由<b>線積分基本定理</b>：\(\int_C\vec F\cdot d\vec r=xy\big|_{(1,0)}^{(0,1)}=0-0=\boxed0\)。""",
r"""參數化驗算：\(x=1-t\)，\(y=t\)，\(t\in[0,1]\)：\(\int_0^1[t(-1)+(1-t)]dt=\int_0^1(1-2t)dt=0\)。"""]),
]
# ---------- 110 (partial) ----------
Y = "nthu110"
D += [
P("N110-1","nthu110","1",G,"t1",r"""(10%) 求極限 \[\lim_{n\to\infty}\left[\left(3+\tfrac2n\right)\left(3+\tfrac4n\right)\left(3+\tfrac6n\right)\cdots\left(3+\tfrac{2n}n\right)\right]^{1/n}.\]""",[
r"""取對數：\(\ln a_n=\frac1n\sum_{k=1}^n\ln\left(3+2\cdot\frac kn\right)\)，這是 \(h(x)=\ln(3+2x)\) 在 \([0,1]\) 的右端點黎曼和；\(h\) 連續，所以 \(\ln a_n\to\int_0^1\ln(3+2x)dx\)。""",
r"""令 \(u=3+2x\)：\(\int_0^1\ln(3+2x)dx=\frac12\int_3^5\ln u\,du=\frac12[u\ln u-u]_3^5=\frac{5\ln5-3\ln3}2-1\)。""",
r"""由 \(e^t\) 連續：\(\lim a_n=\exp\left(\frac{5\ln5-3\ln3}2-1\right)=\dfrac{5^{5/2}}{3^{3/2}e}=\boxed{\dfrac{25\sqrt{15}}{9e}}\approx3.958\)。數值檢驗一致。"""]),
P("N110-2A","nthu110","2(A)",G,"t2",r"""(5%) 試判斷下列敘述是否正確並說明原因（題幹依阿摩轉錄）：若函數在定義域中的 \(a\) 點為連續，則 \(f\) 在 \(a\) 點可微分。""",[
r"""不正確。反例：\(f(x)=|x|\) 在 0 連續，但左導數 \(-1\)、右導數 \(1\)，不可微。""",
r"""正確的方向是「可微 ⇒ 連續」：\(f(x)-f(a)=\frac{f(x)-f(a)}{x-a}(x-a)\to f'(a)\cdot0=0\)。"""]),
P("N110-2B","nthu110","2(B)",G,"t2",r"""(5%) 若函數 \(f\) 與 \(g\) 在某一點 \(c\) 為連續，則函數 \(fg\) 在 \(c\) 點連續。""",[
r"""正確。由極限的乘法律：\(\lim_{x\to c}f(x)g(x)=\lim f(x)\cdot\lim g(x)=f(c)g(c)\)。""",
r"""以定義證明：\(|fg(x)-fg(c)|\le|f(x)||g(x)-g(c)|+|g(c)||f(x)-f(c)|\)，而 \(f\) 在 \(c\) 附近有界（連續），兩項都 \(\to0\)。"""]),
P("N110-3A","nthu110","3(A)",G,"t4",r"""(5%) 計算 \(\displaystyle\int_0^1(2x+1)\sin(x^2+x-1)\,dx\)。""",[
r"""令 \(u=x^2+x-1\)，\(du=(2x+1)dx\)；\(x=0\to u=-1\)，\(x=1\to u=1\)。""",
r"""\(\int_{-1}^1\sin u\,du=0\)（奇函數在對稱區間）。答：\(\boxed0\)。"""]),
P("N110-3B","nthu110","3(B)",G,"t4",r"""(5%) 計算 \(\displaystyle\int_0^{\pi/4}\sec^4\theta\tan^3\theta\,d\theta\)。""",[
r"""\(\sec^4\theta=\sec^2\theta\cdot(1+\tan^2\theta)\)。令 \(u=\tan\theta\)，\(du=\sec^2\theta\,d\theta\)，\(u:0\to1\)：""",
r"""\[\int_0^1(1+u^2)u^3du=\frac14+\frac16=\boxed{\frac5{12}}.\]"""]),
P("N110-4","nthu110","4",G,"t4",r"""(10%) 給定函數 \(f(x)=x^3+x^2\)，\(x\in[0,1]\)，且令 \(f^{-1}:[0,2]\to[0,1]\) 為 \(f\) 的反函數，求下列定積分值：\[\int_0^2f^{-1}(y)\,dy.\]""",[
r"""\(f'(x)=3x^2+2x>0\)（\(x\in(0,1]\)），\(f\) 在 \([0,1]\) 嚴格遞增、\(C^1\)，\(f(0)=0\)，\(f(1)=2\)。""",
r"""代換 \(y=f(x)\)，\(dy=f'(x)dx\)：\(\int_0^2f^{-1}(y)dy=\int_0^1xf'(x)dx\)。分部積分：\(=[xf(x)]_0^1-\int_0^1f(x)dx=2-\left(\frac14+\frac13\right)\)。""",
r"""答：\(\boxed{\frac{17}{12}}\)。幾何意義：\(\int f^{-1}\) 加上 \(\int f\) 等於矩形 \([0,1]\times[0,2]\) 的面積 2。"""]),
P("N110-5","nthu110","5",G,"t5",r"""(10%) 令 \(a>0\)，\(b>0\) 且 \(R\) 為曲線 \(\frac{x^2}{a^2}+\frac{y^2}{b^2}=1\) 所圍成的橢圓平面區域。求 \(R\) 繞著 \(x\)-軸旋轉所形成之旋轉體的體積。""",[
r"""繞 \(x\) 軸用圓盤法：截面半徑 \(y=b\sqrt{1-x^2/a^2}\)（取上半部即可，下半部旋轉後重合）。""",
r"""\[V=\pi\int_{-a}^ab^2\left(1-\frac{x^2}{a^2}\right)dx=\pi b^2\left(2a-\frac{2a}3\right)=\boxed{\frac43\pi ab^2}.\] \(a=b\) 時退化為球體積，合理。"""]),
P("N110-6","nthu110","6",G,"t6",r"""(10%) 令 \(\{F_n\}_{n\in\mathbb N}\) 為費布那西數列，亦即 \(\{F_n\}\) 滿足下列遞迴關係式：\(F_{n+2}=F_{n+1}+F_n\)，\(n\in\mathbb N\)，\(F_0=1=F_1\)。試求下列極限值：\[\lim_{n\to\infty}\frac{F_n}{\left(\frac{1+\sqrt5}2\right)^n}.\]""",[
r"""特徵方程 \(r^2=r+1\)，根 \(\varphi=\frac{1+\sqrt5}2\)、\(\psi=\frac{1-\sqrt5}2\)。線性遞迴的解空間是二維，由 \(\varphi^n\)、\(\psi^n\) 張成，所以 \(F_n=A\varphi^n+B\psi^n\)。""",
r"""由 \(F_0=F_1=1\)：\(A+B=1\)，\(A\varphi+B\psi=1\)。解得 \(A=\frac{1-\psi}{\varphi-\psi}=\frac{\varphi}{\sqrt5}\)，\(B=-\frac{\psi}{\sqrt5}\)（用 \(1-\psi=\varphi\)，\(\varphi-\psi=\sqrt5\)），即 \(F_n=\frac{\varphi^{n+1}-\psi^{n+1}}{\sqrt5}\)。""",
r"""\(\frac{F_n}{\varphi^n}=\frac{\varphi}{\sqrt5}-\frac{\psi}{\sqrt5}\left(\frac\psi\varphi\right)^n\)，而 \(|\psi/\varphi|<1\)，第二項 \(\to0\)。""",
r"""答：\(\boxed{\dfrac{\varphi}{\sqrt5}=\dfrac{5+\sqrt5}{10}}\approx0.7236\)。（注意本題 \(F_0=F_1=1\)，與 \(F_0=0\) 的慣例差一個下標。）"""]),
P("N110-7B","nthu110","7(B)",G,"t6",r"""(5%) 求下列無窮級數的和：\(\displaystyle\sum_{n=1}^\infty\frac{n^2}{2^n}\)。（原題 (A) 的函數 \(g(x)\) 在轉錄來源中缺圖，這裡獨立求解。）""",[
r"""從 \(\frac1{1-x}=\sum_{n\ge0}x^n\)（\(|x|<1\)）出發。冪級數在收斂區間內可逐項微分。""",
r"""微分並乘 \(x\)：\(\sum nx^n=\frac{x}{(1-x)^2}\)；再微分並乘 \(x\)：\(\sum n^2x^n=x\frac{d}{dx}\frac{x}{(1-x)^2}=\frac{x(1+x)}{(1-x)^3}\)。""",
r"""代 \(x=\frac12\)：\(\frac{\frac12\cdot\frac32}{\frac18}=\boxed6\)。"""]),
P("N110-9","nthu110","9",G,"t7",r"""(10%) 求二變數函數 \(f(x,y)=x^4+2y^2-4xy+2\) 的相對極值 (relative extrema)。""",[
r"""\(f_x=4x^3-4y\)，\(f_y=4y-4x\)。\(f_y=0\Rightarrow y=x\)，代入 \(x^3=x\Rightarrow x=0,\pm1\)。臨界點 \((0,0)\)、\((1,1)\)、\((-1,-1)\)。""",
r"""\(f_{xx}=12x^2\)，\(f_{xy}=-4\)，\(f_{yy}=4\)，\(D=48x^2-16\)。""",
r"""\((0,0)\)：\(D=-16<0\)，鞍點。\((\pm1,\pm1)\)：\(D=32>0\)，\(f_{xx}=12>0\)，相對極小，值 \(1+2-4+2=\boxed1\)。無相對極大值。"""]),
]
