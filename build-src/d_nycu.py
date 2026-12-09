# 陽明交大 114 微積分會考（進階挑戰，難度一般高於清華丙組）
from common import P
R,A="研究所程度","進階"
F,S="nycu114F","nycu114S"
def K(x): return r"""<span class="key">官方答案：%s</span>"""%x
D = [
P("Y114F-1",F,"單選 1",R,"t3",r"""設 \(k\) 為實數，\(f(x)=\dfrac{1-\cos(kx)}{x}\)（\(x\neq0\)），\(f(0)=0\)。求 \(f'(0)\)。(A) 0 (B) \(\frac k2\) (C) \(\frac{k^2}2\) (D) 不存在""",[
r"""導數定義：\(f'(0)=\lim_{x\to0}\frac{f(x)-0}{x}=\lim\frac{1-\cos kx}{x^2}\)。""",
r"""\(k=0\) 時為 0；\(k\ne0\)：\(1-\cos kx=2\sin^2\frac{kx}2\)，\(\frac{2\sin^2(kx/2)}{x^2}=\frac{k^2}2\left(\frac{\sin(kx/2)}{kx/2}\right)^2\to\frac{k^2}2\)。兩情形都等於 \(\frac{k^2}2\)。"""+K("C")]),
P("Y114F-2",F,"單選 2",R,"t3",r"""設 \(a>0\)，\(F(x)=e^x+\frac15x^5-\frac{2\sqrt a}3x^3+ax\)。方程式 \(F(x)=0\) 在 \(\mathbb R\) 上有幾個實根？(A) 0 (B) 1 (C) 2 (D) 3""",[
r"""\(F'(x)=e^x+x^4-2\sqrt ax^2+a=e^x+(x^2-\sqrt a)^2>0\)，由均值定理 \(F\) 嚴格遞增，至多一根。""",
r"""\(x\to-\infty\)：\(\frac{x^5}5\) 主導，\(F\to-\infty\)；\(x\to+\infty\)：\(F\to+\infty\)。由中間值定理至少一根。恰一根。"""+K("B")]),
P("Y114F-3",F,"單選 3",R,"t3",r"""\(g\) 在 \(\mathbb R\) 可微，\(g(0)=1\)，且 \((g(x))^2+(x^2+3x+2)g(x)-3=0\) 對所有 \(x\)。求 \(g'(0)\)。(A) \(-3\) (B) \(-\frac34\) (C) \(\frac34\) (D) 3""",[
r"""兩邊微分：\(2gg'+(2x+3)g+(x^2+3x+2)g'=0\)。代 \(x=0\)、\(g=1\)：\(2g'+3+2g'=0\)，\(g'(0)=-\frac34\)。"""+K("B")]),
P("Y114F-4",F,"單選 4",R,"t3",r"""求曲線 \(y=f(x)=\dfrac{e^x}{1+x}\) 的反曲點個數。(A) 0 (B) 1 (C) 2 (D) 3""",[
r"""定義域 \(x\neq-1\)。\(y'=\frac{xe^x}{(1+x)^2}\)，\(y''=\frac{e^x(x^2+1)}{(1+x)^3}\)。""",
r"""\(e^x(x^2+1)>0\)，\(y''\) 只在 \(x=-1\) 變號，但 \(-1\) 不在定義域（曲線上沒有這點），所以沒有反曲點。"""+K("A")]),
P("Y114F-5",F,"單選 5",R,"t4",r"""求 \(I=\displaystyle\int_0^1\left(xe^{2x}+\sec\frac{\pi x}4\right)dx\)。(A) \(\frac{e^2+1}4+\frac4\pi\ln(\sqrt2+1)\) (B) \(\frac{e^2-1}4+\frac4\pi\ln(\sqrt2-1)\) (C) \(\frac{e^2+1}4+\frac8\pi\ln(\sqrt2+1)\) (D) \(\frac{e^2-1}4+\frac8\pi\ln(\sqrt2-1)\)""",[
r"""分部積分：\(\int_0^1xe^{2x}dx=\left[\frac{xe^{2x}}2-\frac{e^{2x}}4\right]_0^1=\frac{e^2+1}4\)。""",
r"""\(\int_0^1\sec\frac{\pi x}4dx=\frac4\pi\left[\ln|\sec u+\tan u|\right]_0^{\pi/4}=\frac4\pi\ln(\sqrt2+1)\)。"""+K("A")]),
P("Y114F-6",F,"單選 6",A,"t1",r"""\(f\) 可微，\(\lim_{x\to6}f(x)=0\)，\(\lim_{x\to6}f'(x)=1\)。求 \[\lim_{x\to6}\frac{\int_6^x\left(6t\int_t^6f(u)\,du\right)dt}{(6-x)^3}.\] (A) 2 (B) 4 (C) 6 (D) 8""",[
r"""\(f\) 可微故連續，\(f(6)=0\)；\(f'\) 在 6 附近有極限 1，由均值定理 \(f'(6)=1\)。分子分母在 \(x\to6\) 都 \(\to0\)，用 L'Hôpital（分子由 FTC 可微）。""",
r"""一次：\(\frac{6x\int_x^6f}{-3(6-x)^2}\)，仍 \(\frac00\)。二次：分子導數 \(6\int_x^6f-6xf(x)\)，分母 \(6(6-x)\)，仍 \(\frac00\)。三次：分子導數 \(-6f-6f-6xf'(x)\to-36\)，分母導數 \(-6\)。""",
r"""極限 \(=\frac{-36}{-6}=6\)。（每一步後一個極限存在，L'Hôpital 合法。）"""+K("C")]),
P("Y114F-7",F,"單選 7",A,"t1",r"""求 \(\displaystyle\lim_{n\to\infty}\left\{\frac{\cos\frac\pi{2n}}{\pi-n}+\frac{\cos\frac{2\pi}{2n}}{\pi-n}+\cdots+\frac{\cos\frac{n\pi}{2n}}{\pi-n}\right\}\)。(A) \(\frac2\pi\) (B) \(\pi\) (C) \(-\pi\) (D) \(-\frac2\pi\)""",[
r"""和 \(=\frac{n}{\pi-n}\cdot\frac1n\sum_{k=1}^n\cos\left(\frac\pi2\cdot\frac kn\right)\)。\(\frac n{\pi-n}\to-1\)；黎曼和 \(\to\int_0^1\cos\frac{\pi x}2dx=\frac2\pi\)。""",
r"""極限 \(=-\frac2\pi\)。"""+K("D")]),
P("Y114F-8",F,"單選 8",A,"t5",r"""過原點的直線把拋物線 \(y=2x-4x^2\) 與 \(x\) 軸所圍區域分成面積相等的兩塊。求直線斜率。（四個選項皆為 \(2-\sqrt[3]{\cdot}\) 形式，詳見原卷。）""",[
r"""總面積 \(\int_0^{1/2}(2x-4x^2)dx=\frac1{12}\)。直線 \(y=mx\)（\(0<m<2\)）與拋物線交於 \(x=\frac{2-m}4\)。""",
r"""直線上方部分面積 \(\int_0^{(2-m)/4}((2-m)x-4x^2)dx=\frac{(2-m)^3}{96}\)，令其 \(=\frac1{24}\)：\((2-m)^3=4\)，\(m=2-\sqrt[3]4\)。"""+K("D")]),
P("Y114F-9",F,"單選 9",A,"t5",r"""\(y=e^{x^2}\)，\(0\le x\le1\)。\(I_1\)：曲線下區域繞 \(x=-6\) 的旋轉體積；\(I_2\)：曲線繞 \(x\) 軸的旋轉曲面面積；\(I_3\)：弧長。何者正確？(A) \(I_1>I_2>I_3\) (B) \(I_2>I_1>I_3\) (C) \(I_1>I_3>I_2\) (D) \(I_2>I_3>I_1\)""",[
r"""\(I_1=2\pi\int_0^1(x+6)e^{x^2}dx=2\pi\left[\frac{e-1}2+6\int_0^1e^{x^2}dx\right]\)；\(e^{x^2}\ge1+x^2\) 給 \(\int_0^1e^{x^2}\ge\frac43\)，所以 \(I_1\ge2\pi(8+\frac{e-1}2)\approx55.7\)。""",
r"""\(I_2=2\pi\int_0^1e^{x^2}\sqrt{1+4x^2e^{2x^2}}dx\le2\pi\int_0^1e^{x^2}(1+2xe^{x^2})dx=2\pi\left[\int_0^1e^{x^2}+\frac{e^2-1}2\right]\)。由 \(e^t\) 凸，\(e^{t}\le1+(e-1)t\)（\(t\in[0,1]\)），\(\int_0^1e^{x^2}\le1+\frac{e-1}3\)，故 \(I_2\le2\pi\cdot4.77\approx30.0<I_1\)。""",
r"""\(y\ge1\)，所以 \(I_2=2\pi\int y\,ds\ge2\pi I_3>I_3\)。結論 \(I_1>I_2>I_3\)（數值 60.54、23.20、2.128）。"""+K("A")]),
P("Y114F-10",F,"單選 10",A,"t4",r"""\(a,b\) 為正整數，\(1\le a\le3\)、\(1\le b\le5\)。有多少組 \((a,b)\) 使 \(\displaystyle\int_0^{\pi/2}\frac{(1-\cos x)^a}{x^b}dx\) 收斂？(A) 9 (B) 10 (C) 11 (D) 12""",[
r"""唯一瑕點 \(x=0\)。\(\frac{1-\cos x}{x^2}\to\frac12\)，所以被積函數 \(\sim\frac{x^{2a-b}}{2^a}\)，由<b>極限比較審斂法</b>（正函數），收斂 \(\iff b-2a<1\iff b\le2a\)。""",
r"""\(a=1\)：\(b=1,2\)（2 組）；\(a=2\)：\(b\le4\)（4 組）；\(a=3\)：\(b\le5\)（5 組）。共 11 組。"""+K("C")]),
P("Y114F-11",F,"多選 11",A,"t2",r"""下列何者正確？(A) 在 \((a,b)\) 連續的函數在 \((a,b)\) 都有反導函數。(B) 在 \((a,b)\) 連續的函數都取得絕對最小值。(C) 若 \(f'(x)<0\) 對所有 \(x\)，則 \(\lim_{x\to\infty}f(x)=-\infty\)。(D) 若 \(f(0)=0\) 且 \(f'\) 在 \((0,\infty)\) 遞增，則 \(\frac{f(x)}x\) 在 \((0,\infty)\) 遞增。""",[
r"""(A) 對。取 \(c\in(a,b)\)，\(F(x)=\int_c^xf\)，由微積分基本定理 \(F'=f\)。""",
r"""(B) 錯。\(f(x)=x\) 在 \((0,1)\) 無最小值（開區間，極值定理不適用）。""",
r"""(C) 錯。\(f=e^{-x}\)，\(f'<0\) 但極限為 0。""",
r"""(D) 對（假設 \(f\) 在 \([0,\infty)\) 連續）。\(\left(\frac fx\right)'=\frac{xf'(x)-f(x)}{x^2}\)；由均值定理 \(f(x)=f(x)-f(0)=xf'(\xi)\)，\(\xi\in(0,x)\)，\(f'\) 遞增故 \(f'(\xi)\le f'(x)\)，分子 \(\ge0\)。"""+K("AD")]),
P("Y114F-12",F,"多選 12",A,"t1",r"""\(p>0\)，\(f(x)=\displaystyle\lim_{n\to\infty}\frac{x^{n+p}-x^{-n}}{x^n+x^{-n}}\)，\(x>0\)。何者正確？(A) \(|\lim_{x\to1^+}f-\lim_{x\to1^-}f|=p\) 對所有 \(p\ge2\)。(B) \(x>1\) 時 \(f=x^p\)。(C) \(0<x<1\) 時 \(f=-1\)。(D) \(\lim_{x\to0^+}f\) 存在。""",[
r"""\(x>1\)：分子分母同除 \(x^n\)：\(\frac{x^p-x^{-2n}}{1+x^{-2n}}\to x^p\)。(B) 對。""",
r"""\(0<x<1\)：同除 \(x^{-n}\)：\(\frac{x^{2n+p}-1}{x^{2n}+1}\to-1\)。(C) 對；故 (D) 極限 \(-1\) 存在，對。""",
r"""\(x=1\)：\(f=0\)。跳躍 \(|1-(-1)|=2\)，與 \(p\) 無關，(A) 錯（例如 \(p=3\)）。"""+K("BCD")]),
P("Y114F-13",F,"多選 13",A,"t3",r"""\(f(x)=\tan^{-1}(g(x))\)，\(g\) 在開區間 \(I\) 可微。何者正確？(A) \(f\) 的值域包含於 \((-\frac\pi2,\frac\pi2)\)。(B) 若 \(g'>0\) 則 \(f\) 在 \(I\) 遞增。(C) 若 \(g=e^x\cos x\)，則 \(f'(0)=-\frac12\)。(D) 若 \(|g'|\le M\)，則 \(|f'|\le M\)。""",[
r"""(A) 對，\(\tan^{-1}\) 的值域。(B) 對：\(f'=\frac{g'}{1+g^2}>0\)。""",
r"""(C) 錯：\(g(0)=1\)，\(g'=e^x(\cos x-\sin x)\)，\(g'(0)=1\)，\(f'(0)=\frac12\)。""",
r"""(D) 對：\(|f'|=\frac{|g'|}{1+g^2}\le|g'|\le M\)。"""+K("ABD")]),
P("Y114F-14",F,"多選 14",A,"t1",r"""\(f(x)=\dfrac{\tan(\pi x)}{\sqrt{x(x-2)}}\)。何者正確？(A) \(y=0\) 是水平漸近線。(B) \(x=2\) 是鉛直漸近線。(C) \(x=-\frac12\) 是鉛直漸近線。(D) \(x=\frac52\) 是鉛直漸近線。""",[
r"""定義域：\(x(x-2)>0\Rightarrow x<0\) 或 \(x>2\)，並去掉 \(\tan\) 無定義點。""",
r"""(A) 錯：\(x\to\pm\infty\) 時在每個 \(x=k+\frac12\) 附近 \(\tan\) 無界，極限不存在。""",
r"""(B) 錯：\(x\to2^+\)，\(\tan(\pi x)=\tan(\pi(x-2))\sim\pi(x-2)\)，\(\frac{\pi(x-2)}{\sqrt{x}\sqrt{x-2}}\to0\)。""",
r"""(C)(D) 對：\(-\frac12\)、\(\frac52\) 在定義域邊（附近有定義），\(\tan\) 趨近 \(\pm\infty\)，分母有限非零。"""+K("CD")]),
P("Y114F-15",F,"多選 15",A,"t5",r"""曲線 \(C\)：\(x=a(1+\cos t)\sin t\)，\(y=a(1+\cos t)\cos t\)，\(0\le t<2\pi\)，\(a>0\)。何者正確？(A) 對 \(y\) 軸對稱。(B) 恰有三點切線水平。(C) 弧長為 \(\int_0^{2\pi}a\sqrt{2(1+\cos t)}dt\)。(D) 所圍面積 \(\frac32\pi a^2\)。""",[
r"""這是心臟線 \(r=a(1+\cos t)\)，\(t\) 為從正 \(y\) 軸量起的角。(A) \(t\mapsto-t\)：\(x\mapsto-x\)、\(y\) 不變，對稱，對。""",
r"""(B) \(\frac{dy}{dt}=-a(\sin t+\sin2t)=-a\sin t(1+2\cos t)\)，零點 \(t=0,\frac{2\pi}3,\pi,\frac{4\pi}3\)。\(t=\pi\) 時 \(\frac{dx}{dt}=a(\cos t+\cos2t)=0\) 也為 0，是尖點（原點），用 \(\cos t+\cos2t=2\cos\frac{3t}2\cos\frac t2\)、\(\sin t=2\sin\frac t2\cos\frac t2\) 化簡：\(\frac{dy}{dx}=-\frac{\sin(t/2)(1+2\cos t)}{\cos(3t/2)}\)，\(t\to\pi\) 時分子 \(\to1\)、分母 \(\to0\)，切線鉛直。其餘三點 \(\frac{dx}{dt}\ne0\)，水平切線恰三點，對。""",
r"""(C) 極座標弧長 \(\int\sqrt{r^2+r'^2}dt=\int a\sqrt{(1+\cos t)^2+\sin^2t}dt=\int a\sqrt{2(1+\cos t)}dt\)，對。""",
r"""(D) 面積 \(\frac12\int_0^{2\pi}a^2(1+\cos t)^2dt=\frac{a^2}2(2\pi+\pi)=\frac32\pi a^2\)，對。"""+K("ABCD")]),
P("Y114F-F1A",F,"填充 (A)",A,"t5",r"""拋物線 \(y=f(x)=ax^2+bx+2025\ln c\) 通過原點，且 \(0\le x\le1\) 時 \(f\ge0\)。(A) 求 \(x=0,x=1,y=0,y=f(x)\) 所圍區域繞 \(x\) 軸的旋轉體積 \(V\)。""",[
r"""過原點：\(2025\ln c=0\Rightarrow c=1\)，\(f=ax^2+bx\)。""",
r"""圓盤法：\(V=\pi\int_0^1(ax^2+bx)^2dx=\pi\left(\frac{a^2}5+\frac{ab}2+\frac{b^2}3\right)\)。"""+K("\\(\\pi(a^2/5+ab/2+b^2/3)\\)，\\(c=1\\)")]),
P("Y114F-F1B",F,"填充 (B)",A,"t5",r"""(B) 若該區域面積為 \(\frac13\)，求使 \(V\) 為絕對最小的 \(a,b,c\)。""",[
r"""面積 \(\int_0^1(ax^2+bx)dx=\frac a3+\frac b2=\frac13\Rightarrow b=\frac23(1-a)\)。""",
r"""代入：\(\frac V\pi=\frac{a^2}5+\frac a3(1-a)+\frac4{27}(1-a)^2=\frac{1}{135}\left(2a^2+5a+20\right)\)（展開整理），是開口向上的二次函數，頂點 \(a=-\frac54\)。""",
r"""\(b=\frac23\cdot\frac94=\frac32\)，\(c=1\)。檢查 \(f=x(\frac32-\frac54x)\ge0\) 在 \([0,1]\) 成立（\(f(1)=\frac14\)），所以是可行解，\(V_{\min}=\frac\pi8\)。""",
r"""<span class="note">備註：</span>官方答案檔印成「5/4, 3/2, 1」，負號遺失；正確為 \(a=-\frac54\)，已數值驗證（\(a=-\frac54\) 時 \(V/\pi=0.125\) 最小）。"""]),
P("Y114F-C1A",F,"計算 (A)",R,"t4",r"""\(\dfrac{u^2}{(1+u^2)(1+2u^2)}=\dfrac\alpha{1+u^2}+\dfrac\beta{1+2u^2}\)，求 \(\alpha,\beta\)。""",[
r"""通分：\(u^2=\alpha(1+2u^2)+\beta(1+u^2)\)，比較係數：\(\alpha+\beta=0\)，\(2\alpha+\beta=1\)，得 \(\alpha=1\)，\(\beta=-1\)。"""]),
P("Y114F-C1B",F,"計算 (B)",A,"t4",r"""求 \(I=\displaystyle\int_0^\infty\frac{u^2}{(1+u^2)(1+2u^2)}du\)。""",[
r"""被積函數 \(\le\frac1{2u^2}\)（\(u\ge1\)），瑕積分收斂。由 (A)：\(I=\lim_{M\to\infty}\left[\arctan u-\frac1{\sqrt2}\arctan(\sqrt2u)\right]_0^M=\frac\pi2-\frac\pi{2\sqrt2}=\frac\pi2\left(1-\frac1{\sqrt2}\right)\)。數值驗證一致。"""]),
P("Y114F-C1C",F,"計算 (C)",A,"t4",r"""求 \(\displaystyle\int_0^{1/2}\frac{x^2}{(1+x^2)\sqrt{1-x^2}}dx\)。""",[
r"""令 \(x=\sin\theta\)，\(\theta\in[0,\frac\pi6]\)，\(dx=\cos\theta d\theta\)，\(\sqrt{1-x^2}=\cos\theta\)：\(\int_0^{\pi/6}\frac{\sin^2\theta}{1+\sin^2\theta}d\theta=\frac\pi6-\int_0^{\pi/6}\frac{d\theta}{1+\sin^2\theta}\)。""",
r"""令 \(u=\tan\theta\)：\(\frac{d\theta}{1+\sin^2\theta}=\frac{du}{1+2u^2}\)，\(u:0\to\frac1{\sqrt3}\)，積分 \(=\frac1{\sqrt2}\arctan\frac{\sqrt2}{\sqrt3}\)。""",
r"""答：\(\frac\pi6-\frac1{\sqrt2}\arctan\frac{\sqrt6}3\)。數值驗證一致。"""]),
# ---- 甲(二) ----
P("Y114S-1",S,"單選 1",R,"t5",r"""\(D\) 為極座標曲線 \(r^2=2\cos2\theta\)（\(-\frac\pi4\le\theta\le\frac\pi4\)）右環所圍區域，求面積。(A) \(\frac12\) (B) 1 (C) 2 (D) 4""",[
r"""\(A=\frac12\int_{-\pi/4}^{\pi/4}r^2d\theta=\frac12\int_{-\pi/4}^{\pi/4}2\cos2\theta\,d\theta=[\tfrac12\sin2\theta]_{-\pi/4}^{\pi/4}=1\)。"""+K("B")]),
P("Y114S-2",S,"單選 2",R,"t7",r"""\(z\) 為 \(u,v\) 的可微函數，\(u,v\) 為 \(x,y\) 的可微函數。在 \((x_0,y_0)\)：\(z_u=3\)，\(z_v=-1\)，\(u_x=2\)，\(u_y=1\)，\(v_x=-2\)，\(z_y=7\)。求 \(v_y\)。(A) \(-4\) (B) \(-2\) (C) 2 (D) 4""",[
r"""<b>連鎖律</b>：\(z_y=z_uu_y+z_vv_y=3\cdot1-v_y=7\Rightarrow v_y=-4\)。"""+K("A")]),
P("Y114S-3",S,"單選 3",R,"t7",r"""\(f\) 在 \((1,2)\) 可微，曲面 \(z=f(x,y)\) 在 \((1,2,3)\) 的切平面為 \(2x-y+z=3\)。求 \(f(1,2)+f_x(1,2)+f_y(1,2)\)。""",[
r"""切平面 \(z=3-2x+y\)，與 \(z=f(1,2)+f_x(x-1)+f_y(y-2)\) 比較：\(f_x=-2\)，\(f_y=1\)，\(f(1,2)=3\)。和為 2。"""+K("D")]),
P("Y114S-4",S,"單選 4",R,"t6",r"""冪級數 \(\displaystyle\sum_{n\ge1}\left(\frac{4^n}{\sqrt n}+n\right)x^{2n}\) 的收斂區間？(A) \((-\frac12,\frac12)\) (B) \((-1,1)\) (C) \((-\frac12,\frac12]\) (D) \([-1,1]\)""",[
r"""拆成 \(\sum\frac{(4x^2)^n}{\sqrt n}\) 與 \(\sum n(x^2)^n\)：前者在 \(4x^2<1\) 收斂、\(>1\) 發散；後者在 \(x^2<1\) 收斂。故 \(|x|<\frac12\) 收斂；\(\frac12<|x|<1\) 時前者發散、後者收斂，和發散。""",
r"""\(x=\pm\frac12\)：項 \(=\frac1{\sqrt n}+\frac n{4^n}\)，\(\sum\frac1{\sqrt n}\) 發散。答案 \((-\frac12,\frac12)\)。"""+K("A")]),
P("Y114S-5",S,"單選 5",R,"t7",r"""\(f\) 在 \((x_0,y_0)\) 可微，\(u=\langle\frac{\sqrt2}2,\frac{\sqrt2}2\rangle\)，\(v=\langle\frac12,\frac{\sqrt3}2\rangle\)，\(w=\langle-\frac{\sqrt3}2,-\frac12\rangle\)。若 \(D_uf=\sqrt2\)，\(D_vf=\sqrt3\)，求 \(D_wf\)。""",[
r"""可微 ⇒ \(D_\mathbf uf=\nabla f\cdot\mathbf u\)。設 \(\nabla f=(p,q)\)：\(\frac{\sqrt2}2(p+q)=\sqrt2\)，\(\frac p2+\frac{\sqrt3}2q=\sqrt3\)，得 \(p=0\)，\(q=2\)。""",
r"""\(D_wf=-\frac{\sqrt3}2\cdot0-\frac12\cdot2=-1\)。"""+K("A")]),
P("Y114S-6",S,"單選 6",A,"t7",r"""\(D=[0,1]^2\)，\(f(x,y)=\displaystyle\sum_{n=1}^\infty\frac{(xy)^ny}{n!}\)。求 \(\iint_Df\,dA\)。(A) \(e-\frac12\) (B) \(e-\frac32\) (C) \(e-2\) (D) \(e-\frac52\)""",[
r"""\(f=y(e^{xy}-1)\)（指數級數）。Fubini：\(\int_0^1\int_0^1ye^{xy}dx\,dy=\int_0^1(e^y-1)dy=e-2\)；\(\iint y=\frac12\)。""",
r"""答：\(e-\frac52\)。數值驗證一致。"""+K("D")]),
P("Y114S-7",S,"單選 7",R,"t7",r"""\(E\) 為球面 \(x^2+y^2+z^2=4\) 與 \(=9\) 之間的區域，求 \(\iiint_E(x^2+y^2+z^2)dV\)。""",[
r"""球座標：\(\int_0^{2\pi}\int_0^\pi\int_2^3\rho^4\sin\varphi\,d\rho\,d\varphi\,d\theta=4\pi\cdot\frac{243-32}5=\frac{844\pi}5\)。"""+K("C")]),
P("Y114S-8",S,"單選 8",A,"t7",r"""\(D\) 為 \(x+y=0,\ x+y=2,\ x-y=0,\ x-y=1\) 所圍平行四邊形，求 \(\iint_De^{x+y}\cos(x-y)\,dA\)。""",[
r"""<b>變數變換</b> \(u=x+y\)，\(v=x-y\)：\(\left|\frac{\partial(u,v)}{\partial(x,y)}\right|=2\)，\(dA=\frac12du\,dv\)，區域 \([0,2]\times[0,1]\)。""",
r"""\(\frac12\int_0^2e^udu\int_0^1\cos v\,dv=\frac12(e^2-1)\sin1\)。"""+K("B")]),
P("Y114S-9",S,"單選 9",A,"t7",r"""\(E\) 為立方體 \(|x|,|y|,|z|\le1\) 與球 \(x^2+y^2+z^2\le2\) 的交集，其表面積為 \(8\pi-6a+6\pi\)，求 \(a\)。""",[
r"""表面分兩類。(1) 平面部分：面 \(x=1\) 上，球內部分 \(y^2+z^2\le1\)，這個單位圓盤自動滿足 \(|y|,|z|\le1\)，面積 \(\pi\)；6 面共 \(6\pi\)。""",
r"""(2) 球面部分：半徑 \(\sqrt2\) 的球面積 \(8\pi\)，扣掉落在立方體外的 6 個球冠（例如 \(x>1\)）。球冠高 \(h=\sqrt2-1\)，面積 \(2\pi Rh=2\pi\sqrt2(\sqrt2-1)=(4-2\sqrt2)\pi\)。""",
r"""6 個球冠互不重疊（若 \(x>1\) 且 \(y>1\) 則 \(x^2+y^2>2\)，不在球面上）。所以 \(a=(4-2\sqrt2)\pi\)。"""+K("C")]),
P("Y114S-10",S,"單選 10",R,"t6",r"""\(a_n=\ln(1+\frac1n)\)。何者正確？(A) \(\lim na_n\) 不存在 (B) \(\sum a_n\) 收斂 (C) \(\sum(-1)^{n-1}a_n\) 發散 (D) \(\sum a_n^2\) 收斂""",[
r"""(A) \(na_n=\ln(1+\frac1n)^n\to1\)，錯。(B) \(\sum a_n=\lim\ln(N+1)=\infty\)（望遠鏡），錯。(C) \(a_n\) 遞減趨近 0，交錯級數收斂，錯。""",
r"""(D) \(0<a_n<\frac1n\)（\(\ln(1+t)<t\)），\(a_n^2<\frac1{n^2}\)，比較審斂法收斂，對。"""+K("D")]),
P("Y114S-11",S,"多選 11",A,"t7",r"""在下列哪些限制條件下，\(f=x^2-y^2+z^2\) 取得絕對最小值？(A) \(x^4+y^4+z^4=1\) (B) \(x^2-y^2=1\) (C) \(x^2+y^2-z^2=1\) (D) \(x+y+z=0\)""",[
r"""(A) 限制集合有界閉（緊緻），\(f\) 連續，由<b>極值定理</b>取得最小值。""",
r"""(B) \(f=1+z^2\ge1\)，於 \((1,0,0)\) 取得。(C) 代入 \(y^2=1-x^2+z^2\)：\(f=2x^2-1\ge-1\)，於 \((0,1,0)\) 取得。""",
r"""(D) 取 \((s,-2s,s)\)：\(f=-2s^2\to-\infty\)，無最小值。"""+K("ABC")]),
P("Y114S-12",S,"多選 12",A,"t6",r"""下列哪些級數收斂？(A) \(\sum(-1)^n\ln(2+\frac1n)\) (B) \(\sum\frac{\cos n}{n^2+1}\) (C) \(\sum n^{-n}\) (D) \(\sum\sin n\)""",[
r"""(A) 項的絕對值 \(\to\ln2\ne0\)，<b>第 n 項審斂法</b>，發散。(B) \(\left|\frac{\cos n}{n^2+1}\right|\le\frac1{n^2}\)，絕對收斂。(C) \(n^{-n}\le\frac1{n^2}\)（\(n\ge2\)），收斂。""",
r"""(D) 若 \(\sin n\to0\)，則 \(\sin(n+1)=\sin n\cos1+\cos n\sin1\) 推得 \(\cos n\to0\)，與 \(\sin^2n+\cos^2n=1\) 矛盾；項不趨近 0，發散。"""+K("BC")]),
P("Y114S-13",S,"多選 13",A,"t7",r"""\(D\) 為單位圓盤。何者正確？(A) \(\iint xe^{x^2+y^2}dA=0\) (B) \(\iint(x^2-y^2)dA=0\) (C) \(\iint xy\,dA>0\) (D) \(\iint(x+y)^2dA=\iint(x-y)^2dA\)""",[
r"""(A) 被積函數對 \(x\) 為奇、\(D\) 對 \(y\) 軸對稱，對。(B) \(D\) 對 \(y=x\) 對稱，\(\iint x^2=\iint y^2\)，對。""",
r"""(C) \(xy\) 對 \(x\) 為奇，積分為 0，錯。(D) 兩者差 \(4\iint xy=0\)，對。"""+K("ABD")]),
P("Y114S-14",S,"多選 14",A,"t7",r"""\(f=xyz\)，限制 \(x^2+y^2+z^2=3\)，用拉格朗日乘數法解 \(\nabla f=\lambda\nabla g\)、\(g=0\)。何者正確？(A) 若 \(f\) 在 \((x_0,y_0,z_0)\) 取絕對最大值，則 \(x_0^2=y_0^2=z_0^2\)。(B) 任一解都有 \(\lambda=\pm\frac12\)。(C) 最大值為 1。(D) 最大值恰在兩點取得。""",[
r"""方程：\(yz=2\lambda x\)，\(xz=2\lambda y\)，\(xy=2\lambda z\)。分別乘 \(x,y,z\)：\(xyz=2\lambda x^2=2\lambda y^2=2\lambda z^2\)。""",
r"""球面緊緻，最大值存在；在 \((1,1,1)\) 有 \(f=1>0\)，所以最大點的 \(xyz\ne0\)，從而 \(\lambda\ne0\)，\(x^2=y^2=z^2=1\)。(A) 對，(C) 最大值 1，對。""",
r"""(B) 錯：\((0,0,\sqrt3)\)、\(\lambda=0\) 也是解。(D) 錯：\((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)\) 四點。"""+K("AC")]),
P("Y114S-15",S,"多選 15",A,"t7",r"""\(f(x,y)=\dfrac{xy^2}{x^2+y^2}\)（\((x,y)\ne0\)），\(f(0,0)=0\)。何者正確？(A) \(f\) 在原點連續。(B) 對每個單位向量 \(u\)，\(D_uf(0,0)\) 存在。(C) \(D_uf(0,0)=\nabla f(0,0)\cdot u\) 對所有 \(u\)。(D) \(f\) 在原點可微。""",[
r"""(A) \(|f|\le|x|\cdot\frac{y^2}{x^2+y^2}\le|x|\to0\)，對。""",
r"""(B) \(u=(a,b)\)：\(\frac{f(ta,tb)}t=\frac{ab^2}{a^2+b^2}=ab^2\)，存在，對。""",
r"""(C) \(f(x,0)=f(0,y)=0\Rightarrow\nabla f(0,0)=(0,0)\)，但 \(D_uf=ab^2\neq0\)（如 \(a=b=\frac1{\sqrt2}\)），錯。""",
r"""(D) 可微必有 \(D_uf=\nabla f\cdot u\)，(C) 失敗，故不可微，錯。"""+K("AB")]),
P("Y114S-F1A",S,"填充 (a)",R,"t6",r"""\(f(x)=\frac{\ln(1+x)}x\)（\(x\ne0\)），\(f(0)\) 使 \(f\) 在 0 連續，\(f(x)=\sum a_nx^n\)（\(|x|<1\)）。(a) 求 \(a_n\)。""",[
r"""\(\ln(1+x)=\sum_{n\ge1}\frac{(-1)^{n-1}x^n}n\)（\(|x|<1\)），除以 \(x\)：\(f(x)=\sum_{n\ge0}\frac{(-1)^nx^n}{n+1}\)，\(a_n=\frac{(-1)^n}{n+1}\)（\(f(0)=1=a_0\)，與連續延拓一致；冪級數表示唯一）。"""]),
P("Y114S-F1B",S,"填充 (b)",A,"t6",r"""(b) 求 \(\sum a_nx^n\) 的收斂區間。""",[
r"""比值 \(\to|x|\)，\(R=1\)。\(x=1\)：\(\sum\frac{(-1)^n}{n+1}\) 交錯收斂；\(x=-1\)：\(\sum\frac1{n+1}\) 發散。區間 \((-1,1]\)。"""]),
P("Y114S-F1C",S,"填充 (c)",A,"t6",r"""(c) 求 \(\int_0^1f(x)dx\)（可用 \(\sum\frac1{n^2}=\frac{\pi^2}6\)）。""",[
r"""在 \([0,1]\) 上，交錯級數餘項估計：\(\left|\sum_{n>N}\frac{(-1)^nx^n}{n+1}\right|\le\frac{x^{N+1}}{N+2}\le\frac1{N+2}\)，所以級數在 \([0,1]\) <b>均勻收斂</b>，可逐項積分。""",
r"""\(\int_0^1f=\sum_{n\ge0}\frac{(-1)^n}{(n+1)^2}=\sum_{k\ge1}\frac{(-1)^{k-1}}{k^2}\)。偶數項和 \(\sum\frac1{(2m)^2}=\frac14\cdot\frac{\pi^2}6\)，所以交錯和 \(=\frac{\pi^2}6-2\cdot\frac{\pi^2}{24}=\frac{\pi^2}{12}\)。數值驗證一致。"""]),
P("Y114S-C2A",S,"計算 (a)",A,"t7",r"""曲面 \(S\)：球座標 \(\rho=1-\cos\varphi\)（\(\varphi\) 從正 \(z\) 軸量起），\(E\) 為其所圍立體，\(D\) 為 \(E\) 被半平面 \(\theta=\frac\pi3\) 所截的截面。(a) 求 \(E\) 的體積。""",[
r"""\(V=\int_0^{2\pi}\int_0^\pi\int_0^{1-\cos\varphi}\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta=\frac{2\pi}3\int_0^\pi(1-\cos\varphi)^3\sin\varphi\,d\varphi\)。""",
r"""令 \(w=1-\cos\varphi\)，\(w:0\to2\)：\(\frac{2\pi}3\cdot\frac{2^4}4=\frac{8\pi}3\)。"""]),
P("Y114S-C2B",S,"計算 (b)",A,"t7",r"""(b) 求截面 \(D\) 的面積。""",[
r"""半平面 \(\theta=\frac\pi3\) 上，以 \((\rho,\varphi)\) 為該平面上的極座標（\(\varphi\in[0,\pi]\) 從 \(z\) 軸量起），\(D\) 是 \(0\le\rho\le1-\cos\varphi\)。""",
r"""面積 \(=\frac12\int_0^\pi(1-\cos\varphi)^2d\varphi=\frac12\left(\pi+\frac\pi2\right)=\frac{3\pi}4\)（\(\int_0^\pi\cos\varphi=0\)，\(\int_0^\pi\cos^2\varphi=\frac\pi2\)）。"""]),
]
