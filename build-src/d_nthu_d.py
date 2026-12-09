# 清華 111–115：積分應用/ODE、數列級數
from common import P
D = []
G = "研究所程度"
D += [
P("N115-4","nthu115","4",G,"t5",r"""(10%) 實驗室有某種細菌，繁殖速度為每 2 天可增長為原本 3 倍之數量。(A) (5%) 若 2 週後該種細菌數量為 2843.1 萬隻，試問其原本數量為何？(B) (5%) 試問第 16 天時該種細菌數量為多少？""",[
r"""模型：\(P(t+2)=3P(t)\)，固定倍率成長，\(P(t)=P_0\cdot3^{t/2}\)（\(t\) 以天計；等價於 \(P'=kP\) 的解 \(P_0e^{kt}\)，\(e^{2k}=3\)）。""",
r"""(A) 14 天：\(P(14)=P_0\cdot3^7=2187P_0=2843.1\) 萬，\(P_0=\frac{2843.1}{2187}=\boxed{1.3\text{ 萬隻}}\)（13000 隻）。""",
r"""(B) \(P(16)=P_0\cdot3^8=1.3\times6561=\boxed{8529.3\text{ 萬隻}}\)（也等於 \(P(14)\times3\)）。"""]),
P("N114-6","nthu114","6",G,"t5",r"""(10%) 令 \(R\) 為曲線 \(y=\sin^2x\) 與 \(x\) 軸在 \([0,\frac\pi6]\) 區間所圍成之平面區域。求平面區域 \(R\) 繞 \(y\) 軸旋轉所得旋轉體的體積。""",[
r"""圓柱殼法：半徑 \(x\)、高 \(\sin^2x\)，區間在 \(y\) 軸同一側。\[V=2\pi\int_0^{\pi/6}x\sin^2x\,dx=\pi\int_0^{\pi/6}(x-x\cos2x)\,dx.\]""",
r"""\(\int_0^{\pi/6}x\,dx=\frac{\pi^2}{72}\)；分部積分 \(\int_0^{\pi/6}x\cos2x\,dx=\left[\frac{x\sin2x}2+\frac{\cos2x}4\right]_0^{\pi/6}=\frac{\sqrt3\pi}{24}+\frac18-\frac14=\frac{\sqrt3\pi}{24}-\frac18\)。""",
r"""\[V=\pi\left(\frac{\pi^2}{72}-\frac{\sqrt3\pi}{24}+\frac18\right)=\boxed{\frac\pi{72}\left(\pi^2-3\sqrt3\pi+9\right)}\approx0.1111.\] 數值積分檢驗一致。"""]),
P("N112-6","nthu112","6",G,"t5",r"""(10%) 試求下列曲線線段的弧長 (arc length)：\(y=x^{2/3}\)，\(x\in[1,8]\)。""",[
r"""\(L=\int_1^8\sqrt{1+y'^2}dx\)，\(y'=\frac23x^{-1/3}\) 在 \([1,8]\) 連續。\(\sqrt{1+y'^2}=\frac{\sqrt{9x^{2/3}+4}}{3x^{1/3}}\)。""",
r"""令 \(u=9x^{2/3}+4\)，\(du=6x^{-1/3}dx\)；\(x=1\to13\)，\(x=8\to40\)：\[L=\frac1{18}\int_{13}^{40}\sqrt u\,du=\frac1{27}\left(40^{3/2}-13^{3/2}\right)=\boxed{\frac{80\sqrt{10}-13\sqrt{13}}{27}}\approx7.6337.\]""",
r"""合理性：端點 \((1,1)\)、\((8,4)\) 直線距離 \(\sqrt{58}\approx7.616\)，弧長略大；數值積分得 7.63371。"""]),
P("N112-7","nthu112","7",G,"t5",r"""(10%) 試求下列初始值問題 (initial-value problem) 的解：\(\dfrac{dy}{dx}=x^2y\cos x\)，\(y(0)=2\)。""",[
r"""令 \(P(x)=\int_0^xt^2\cos t\,dt\)。分部積分兩次：\(P(x)=x^2\sin x+2x\cos x-2\sin x\)（驗算 \(P'=x^2\cos x\)，\(P(0)=0\)）。""",
r"""方程為 \(y'=P'(x)y\)。\((ye^{-P})'=e^{-P}(y'-P'y)=0\)，所以 \(ye^{-P}\) 為常數 \(=y(0)=2\)。""",
r"""\[y(x)=2\exp\left(x^2\sin x+2x\cos x-2\sin x\right),\quad x\in\mathbb R.\] 上述論證沒有除以 \(y\)，所以解唯一；數值 ODE 解驗證一致。"""]),
P("N111-6","nthu111","6",G,"t5",r"""(5%) 令 \(\Omega\) 為兩曲線 \(y=\sin x\) 和 \(y=\cos x\) 在 \(x=0\) 與 \(x=\frac\pi2\) 之間所圍成之平面區域。試求 \(\Omega\) 之面積。""",[
r"""交點 \(x=\frac\pi4\)。\(x<\frac\pi4\) 時 \(\cos x>\sin x\)，之後相反，必須在交點拆開：\[A=\int_0^{\pi/4}(\cos x-\sin x)dx+\int_{\pi/4}^{\pi/2}(\sin x-\cos x)dx=(\sqrt2-1)+(\sqrt2-1)=\boxed{2\sqrt2-2}.\]"""]),
# ---- 級數 ----
P("N115-6A","nthu115","6(A)",G,"t6",r"""(8%) 判斷下列級數之斂散性：\(\displaystyle\sum_{k=1}^\infty\frac{k}{(1+k^2)^3}\)。""",[
r"""各項為正，\((1+k^2)^3\ge k^6\)，所以 \(0<\frac k{(1+k^2)^3}\le\frac1{k^5}\)。""",
r"""\(\sum\frac1{k^5}\) 是 \(p=5>1\) 的 p-級數，收斂；由<b>比較審斂法</b>，原級數<b>收斂</b>。"""]),
P("N115-6B","nthu115","6(B)",G,"t6",r"""(7%) 判斷下列級數之斂散性：\(\displaystyle\sum_{n=1}^\infty\left(1-\frac1{n+1}\right)^{n^2}\)。""",[
r"""\(a_n=\left(\frac n{n+1}\right)^{n^2}>0\)。<b>根值審斂法</b>：\(a_n^{1/n}=\left(\frac n{n+1}\right)^n=\frac1{(1+1/n)^n}\to\frac1e<1\)。""",
r"""所以級數<b>收斂</b>。"""]),
P("N114-8A","nthu114","8(A)",G,"t6",r"""(8%) 將 \(\frac1{3+2x}\) 表達為冪級數 (power series) 表示式，並求其收斂半徑 (radius of convergence)。""",[
r"""等比級數：\(\frac1{3+2x}=\frac13\cdot\frac1{1-(-\frac{2x}3)}=\frac13\sum_{n\ge0}\left(-\frac{2x}3\right)^n\)，當 \(\left|\frac{2x}3\right|<1\)。""",
r"""\[\frac1{3+2x}=\sum_{n=0}^\infty\frac{(-1)^n2^nx^n}{3^{n+1}},\quad|x|<\tfrac32.\] 收斂半徑 \(R=\frac32\)（\(x=\pm\frac32\) 時項不趨近 0，發散）。"""]),
P("N114-8B","nthu114","8(B)",G,"t6",r"""(7%) 利用 (A) 之結果，求無窮級數 \(\displaystyle\sum_{k=1}^\infty\frac{(-1)^kk}{6^k}\) 之和。""",[
r"""冪級數在收斂區間內可<b>逐項微分</b>：\(-\frac2{(3+2x)^2}=\sum_{n\ge1}\frac{(-1)^n2^nnx^{n-1}}{3^{n+1}}\)，\(|x|<\frac32\)。兩邊乘 \(x\)，代入 \(x=\frac14\)。""",
r"""左邊：\(\frac14\cdot\frac{-2}{(7/2)^2}=-\frac2{49}\)。右邊：\(\sum\frac{(-1)^n2^nn}{4^n3^{n+1}}=\frac13\sum\frac{(-1)^nn}{6^n}=\frac S3\)。""",
r"""\(S=\boxed{-\frac6{49}}\)。交叉檢查：\(\sum nr^n=\frac r{(1-r)^2}\)，\(r=-\frac16\)：\(\frac{-1/6}{49/36}=-\frac6{49}\)。"""]),
P("N111-7","nthu111","7",G,"t6",r"""(10%) 假設數列 \(\{x_n\}\) 滿足 \(x_{n+2}=\frac32x_{n+1}-\frac12x_n\)，\(n\in\mathbb N\)，\(x_1=\frac5{12}\)，\(x_2=\frac13\)。試問數列 \(\{x_n\}\) 是否收斂？若是，其極限值為何？""",[
r"""改寫：\(x_{n+2}-x_{n+1}=\frac12(x_{n+1}-x_n)\)。令 \(d_n=x_{n+1}-x_n\)，公比 \(\frac12\) 的等比數列，\(d_1=-\frac1{12}\)。""",
r"""\(x_n=x_1+\sum_{k=1}^{n-1}d_k=\frac5{12}-\frac1{12}\cdot\frac{1-2^{1-n}}{1/2}=\frac14+\frac13\cdot2^{-n}\)。檢查 \(n=1,2\) 分別得 \(\frac5{12}\)、\(\frac13\)。""",
r"""\(2^{-n}\to0\)，數列收斂，極限 \(\boxed{\frac14}\)。"""]),
P("N111-8","nthu111","8",G,"t6",r"""(10%) 試求出所有正數 \(p\) 使得下列級數收斂：\(\displaystyle\sum_{n=2}^\infty\frac1{n(\ln n)^p}\)。""",[
r"""\(f(x)=\frac1{x(\ln x)^p}\) 在 \([2,\infty)\) 正、連續、遞減，可用<b>積分審斂法</b>。""",
r"""令 \(u=\ln x\)：\(\int_2^M\frac{dx}{x(\ln x)^p}=\int_{\ln2}^{\ln M}u^{-p}du\)。\(p>1\)：\(M\to\infty\) 時收斂；\(0<p<1\)：\(u^{1-p}\to\infty\) 發散；\(p=1\)：\(\ln\ln M\to\infty\) 發散。""",
r"""答：\(\boxed{p>1}\)。"""]),
]
