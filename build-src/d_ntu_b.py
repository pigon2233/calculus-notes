# 台大轉學考 微積分(B) 113、112
from common import P
R,B,A="研究所程度","基礎","進階"
D=[
P("T113-1A","ntu113","Part1 1(a)",R,"t1",r"""求 \(\displaystyle\lim_{x\to0}|x-\tan x|^{1/\ln|x|}\)。""",[
r"""取對數：\(\frac{\ln|x-\tan x|}{\ln|x|}\)。泰勒：\(\tan x=x+\frac{x^3}3+O(x^5)\)，所以 \(|x-\tan x|=\frac{|x|^3}3(1+O(x^2))\)。""",
r"""\(\ln|x-\tan x|=3\ln|x|-\ln3+o(1)\)，除以 \(\ln|x|\to-\infty\) 得 \(\to3\)。原式 \(=\boxed{e^3}\)。"""]),
P("T113-1B","ntu113","Part1 1(b)",R,"t6",r"""\((1+3x)^e\) 在 \(x=0\) 的三次泰勒多項式，以及 \(\displaystyle\lim_{x\to\infty}\left(x^2\left(1+\frac3x\right)^e-x^2-3ex\right)\)。""",[
r"""二項式級數 \((1+u)^\alpha=1+\alpha u+\frac{\alpha(\alpha-1)}2u^2+\frac{\alpha(\alpha-1)(\alpha-2)}6u^3+\cdots\)，\(\alpha=e\)、\(u=3x\)：\[P_3(x)=1+3ex+\frac{9e(e-1)}2x^2+\frac{9e(e-1)(e-2)}2x^3.\]""",
r"""極限：令 \(t=\frac1x\to0^+\)，式子 \(=\frac{(1+3t)^e-1-3et}{t^2}\)。由上面的展開，分子 \(=\frac{9e(e-1)}2t^2+O(t^3)\)，極限 \(\boxed{\frac{9e(e-1)}2}\)。"""]),
P("T113-2","ntu113","Part1 2",R,"t3",r"""方程式 \(2y^x=x+y\) 在 \((0,2)\) 附近定義 \(y=f(x)\)。求 \(f'(0)\)，以及 \(g(x,y)=2y^x-x-y+1\) 的圖形在 \((0,2,1)\) 的切平面。""",[
r"""檢查點：\(2\cdot2^0=2=0+2\)。\(y^x=e^{x\ln y}\)（\(y>0\)）。對 \(x\) 微分時，指數 \(x\ln y(x)\) 的導數（乘積＋連鎖律）是 \(\ln y+x\cdot\frac{y'}y\)。""",
r"""所以 \(2y^x\left(\ln y+\frac{xy'}y\right)=1+y'\)。代 \(x=0,y=2\)：\(2\cdot1\cdot(\ln2+0)=1+y'\Rightarrow f'(0)=\boxed{2\ln2-1}\)。""",
r"""切平面：\(g(0,2)=1\)；\(g_x=2y^x\ln y-1\to2\ln2-1\)；\(g_y=2xy^{x-1}-1\to-1\)。\(z=1+(2\ln2-1)x-(y-2)\)。"""]),
P("T113-3A","ntu113","Part1 3 (6)",R,"t4",r"""求 \(\displaystyle\int\frac{dx}{\sqrt{4x^2+4x}}\)。""",[
r"""配方：\(4x^2+4x=(2x+1)^2-1\)。令 \(u=2x+1\)，\(du=2dx\)：\(\frac12\int\frac{du}{\sqrt{u^2-1}}=\frac12\ln|u+\sqrt{u^2-1}|+C\)（可用 \(u=\sec\theta\) 推得）。""",
r"""答：\(\frac12\ln\left|2x+1+\sqrt{4x^2+4x}\right|+C\)。"""]),
P("T113-3B","ntu113","Part1 3 (7)",R,"t4",r"""求 \(\displaystyle\int_0^1\frac{x^2}{(x^2+1)^2}dx\)。""",[
r"""\(x=\tan\theta\)，\(dx=\sec^2\theta d\theta\)：\(\int_0^{\pi/4}\frac{\tan^2\theta}{\sec^4\theta}\sec^2\theta\,d\theta=\int_0^{\pi/4}\sin^2\theta\,d\theta=\left[\frac\theta2-\frac{\sin2\theta}4\right]_0^{\pi/4}=\boxed{\frac\pi8-\frac14}\)。"""]),
P("T113-3C","ntu113","Part1 3 (8)",R,"t7",r"""\(\displaystyle\iint_D\frac yx\,dA\)，\(D\) 為第一象限中由 \(x^2+y^2=\frac14\)、\(x^2+y^2=x\)、\(y=x\)、\(y=0\) 所圍區域。""",[
r"""極座標：\(x^2+y^2=x\iff r=\cos\theta\)；\(r=\frac12\)；\(0\le\theta\le\frac\pi4\)。在此範圍 \(\cos\theta\ge\frac1{\sqrt2}>\frac12\)，區域為 \(\frac12\le r\le\cos\theta\)。""",
r"""\(\frac yx=\tan\theta\)：\(\int_0^{\pi/4}\tan\theta\int_{1/2}^{\cos\theta}r\,dr\,d\theta=\frac12\int_0^{\pi/4}\left(\sin\theta\cos\theta-\frac{\tan\theta}4\right)d\theta\)。""",
r"""\(=\frac12\left[\frac{\sin^2\theta}2+\frac14\ln\cos\theta\right]_0^{\pi/4}=\frac12\left(\frac14-\frac{\ln2}8\right)=\boxed{\frac18-\frac{\ln2}{16}}\)。數值驗證一致。"""]),
P("T113-4","ntu113","Part1 4",R,"t7",r"""\(\mathbf F=xz\mathbf i+yz\mathbf j+(-z+ey^2)\mathbf k\)，\(S\) 為圓柱面 \(x^2+y^2=1\) 介於 \(z=0\) 與 \(z=2+x\) 之間的部分，向外定向。寫出 \(S\) 的參數化，並求通量。""",[
r"""參數化 \(\mathbf r(\theta,z)=(\cos\theta,\sin\theta,z)\)，\(0\le\theta\le2\pi\)，\(0\le z\le2+\cos\theta\)。""",
r"""\(\mathbf r_\theta\times\mathbf r_z=(-\sin\theta,\cos\theta,0)\times(0,0,1)=(\cos\theta,\sin\theta,0)\)，指向外，正確。""",
r"""\(\mathbf F\cdot\mathbf n=z\cos^2\theta+z\sin^2\theta=z\)。通量 \(=\int_0^{2\pi}\int_0^{2+\cos\theta}z\,dz\,d\theta=\int_0^{2\pi}\frac{(2+\cos\theta)^2}2d\theta=\frac12(8\pi+\pi)=\boxed{\frac{9\pi}2}\)。"""]),
P("T113-P1AB","ntu113","Part2 1(a)(b)",A,"t3",r"""\(f\) 定義在 \(\mathbb R\)，滿足 \(|f(x)-f(0)-3x|\le x^2\)（\(|x|\le1\)）且 \(f(x+y)=f(x)+f(y)+xy(x+y)\)。(a) 求 \(f(0)\)、\(f'(0)\)。(b) 證明 \(f\) 可微並求 \(f'(x)\)。""",[
r"""(a) 令 \(x=y=0\)：\(f(0)=2f(0)\Rightarrow f(0)=0\)。於是 \(\left|\frac{f(h)}h-3\right|\le|h|\)（\(0<|h|\le1\)），夾擠得 \(f'(0)=\lim\frac{f(h)-f(0)}h=3\)。""",
r"""(b) 對任意 \(x\)：\(\frac{f(x+h)-f(x)}h=\frac{f(h)+xh(x+h)}h=\frac{f(h)}h+x(x+h)\to3+x^2\)。所以 \(f\) 處處可微，\(f'(x)=x^2+3\)，進而 \(f(x)=\frac{x^3}3+3x\)。"""]),
P("T113-P1CD","ntu113","Part2 1(c)(d)",A,"t4",r"""(c) 證明 \(f\) 一對一並求 \(\frac{d}{dx}f^{-1}(x)\big|_{x=10/3}\)。(d) 證明 \(a<b\) 時 \(\int_{f(a)}^{f(b)}f^{-1}(x)dx=bf(b)-af(a)-\int_a^bf(x)dx\)，並求 \(\int_0^{10/3}f^{-1}(x)dx\)。""",[
r"""(c) \(f'\ge3>0\)，由均值定理嚴格遞增，所以一對一。\(f(x)=\frac{10}3\iff x^3+9x-10=0\iff(x-1)(x^2+x+10)=0\iff x=1\)。反函數定理：\((f^{-1})'(\frac{10}3)=\frac1{f'(1)}=\boxed{\frac14}\)。""",
r"""(d) \(f\) 是 \(C^1\) 且嚴格遞增。代換 \(x=f(t)\)，\(dx=f'(t)dt\)：\(\int_{f(a)}^{f(b)}f^{-1}(x)dx=\int_a^btf'(t)dt\)。分部積分：\(=[tf(t)]_a^b-\int_a^bf(t)dt\)，得證。""",
r"""\(f(0)=0\)、\(f(1)=\frac{10}3\)：\(\int_0^{10/3}f^{-1}=1\cdot\frac{10}3-0-\int_0^1\left(\frac{t^3}3+3t\right)dt=\frac{10}3-\frac1{12}-\frac32=\boxed{\frac74}\)。"""]),
P("T113-P2A","ntu113","Part2 2(a)",R,"t7",r"""求 \(f(x,y,z)=z\) 在 \(x+y+z=1\) 與 \(x^2+y^2+z^2=3\) 交線上的最大值。""",[
r"""交線是圓（緊緻），最大值存在。由限制：\(x+y=1-z\)，\(x^2+y^2=3-z^2\)。""",
r"""實數 \(x,y\) 存在需 \((x+y)^2\le2(x^2+y^2)\)（因 \((x-y)^2\ge0\)）：\((1-z)^2\le2(3-z^2)\iff3z^2-2z-5\le0\iff(3z-5)(z+1)\le0\)。""",
r"""所以 \(z\le\frac53\)，等號在 \(x=y=-\frac13\)。最大值 \(\boxed{\frac53}\)。（乘數 \(\mu\) 的計算見下一題。）"""]),
P("T113-P2BC","ntu113","Part2 2(b)(c)",A,"t7",r"""(b) \(f\) 在 \(g=c\)、\(h=k\) 上於 \((x_0,y_0,z_0)\) 取局部最大，且 \(\nabla f=\lambda\nabla g+\mu\nabla h\)。若在 \(g=c\)、\(h=k+\epsilon\) 上新的局部最大點 \((x_1,y_1,z_1)\) 靠近原點，證明 \(f(x_1,y_1,z_1)-f(x_0,y_0,z_0)\approx\mu\epsilon\)。(c) 估計 \(z\) 在 \(x+y+z=1\)、\(x^2+y^2+z^2=3.02\) 上的最大值。""",[
r"""(b) 令 \(\Delta=(x_1,y_1,z_1)-(x_0,y_0,z_0)\)。線性近似：\(f(x_1)-f(x_0)\approx\nabla f\cdot\Delta=\lambda\nabla g\cdot\Delta+\mu\nabla h\cdot\Delta\)。同理 \(\nabla g\cdot\Delta\approx g(x_1)-g(x_0)=c-c=0\)，\(\nabla h\cdot\Delta\approx(k+\epsilon)-k=\epsilon\)。所以差 \(\approx\mu\epsilon\)。""",
r"""(c) 在 \((-\frac13,-\frac13,\frac53)\)：\(\nabla z=(0,0,1)=\lambda(1,1,1)+\mu(-\frac23,-\frac23,\frac{10}3)\)。前兩分量 \(\lambda=\frac23\mu\)；第三：\(1=\frac23\mu+\frac{10}3\mu=4\mu\Rightarrow\mu=\frac14\)。""",
r"""\(\epsilon=0.02\)：最大值 \(\approx\frac53+\frac14\cdot0.02=\frac53+0.005\approx\boxed{1.6717}\)。（精確值 \(\frac{2+\sqrt{64.48}}6\approx1.6717\)，近似很準。）"""]),
# ---- 112 ----
P("T112-1","ntu112","1",B,"t1",r"""求 \(\displaystyle\lim_{x\to0}\frac{\sqrt{x+4}-2}{\tan^{-1}(\pi x)}\)。""",[
r"""\(\frac00\) 型，L'Hôpital（兩者在 0 附近可微）：分子導數 \(\frac1{2\sqrt{x+4}}\to\frac14\)，分母導數 \(\frac{\pi}{1+\pi^2x^2}\to\pi\)（連鎖律：\(\tan^{-1}u\) 的導數 \(\frac1{1+u^2}\) 乘 \(u'=\pi\)）。""",
r"""答 \(\boxed{\frac1{4\pi}}\)。"""]),
P("T112-2","ntu112","2",R,"t3",r"""曲線 \(x-\sqrt{xy}+y=3\) 通過 \((4,1)\)，求該點切線方程式。""",[
r"""隱微分（對 \(x\)）：\(\sqrt{xy}\) 是 \(\sqrt w\) 套 \(w=xy\)，連鎖律 \(\frac{1}{2\sqrt{xy}}\cdot(xy)'=\frac{y+xy'}{2\sqrt{xy}}\)。得 \(1-\frac{y+xy'}{2\sqrt{xy}}+y'=0\)。""",
r"""代 \((4,1)\)，\(\sqrt{xy}=2\)：\(1-\frac{1+4y'}4+y'=\frac34=0\)，矛盾！這表示 \(\frac{dy}{dx}\) 在此點<b>不存在</b>。""",
r"""改把 \(x\) 看成 \(y\) 的函數，對 \(y\) 微分：\(x'-\frac{x'y+x}{2\sqrt{xy}}+1=0\)。代入：\(x'-\frac{x'+4}4+1=\frac34x'=0\Rightarrow\frac{dx}{dy}=0\)。切線鉛直：\(\boxed{x=4}\)。""",
r"""重點：隱微分解出 \(y'=\frac{\text{分子}}{\text{分母}}\) 時，分母為 0 要另外處理（隱函數定理中 \(F_y=0\) 的情況）。"""]),
P("T112-3","ntu112","3",R,"t3",r"""\(f(x)=x^6e^{-2x^2}\) 的絕對最大值為何？""",[
r"""\(f'=6x^5e^{-2x^2}+x^6e^{-2x^2}(-4x)=2x^5e^{-2x^2}(3-2x^2)\)。臨界點 \(x=0,\pm\sqrt{3/2}\)。""",
r"""\(f\ge0\)、\(f(0)=0\)，\(|x|\to\infty\) 時 \(f\to0\)（指數衰減勝過多項式）。\(f'\) 在 \(\sqrt{3/2}\) 由正轉負。所以最大值 \(f(\pm\sqrt{3/2})=\left(\frac32\right)^3e^{-3}=\boxed{\frac{27}{8e^3}}\)。"""]),
P("T112-4","ntu112","4",R,"t3",r"""\(g(x)=\dfrac{\ln(x^3)}{\sqrt x}\) 的反曲點 \(x=\)？""",[
r"""\(g=3x^{-1/2}\ln x\)（\(x>0\)）。\(g'=3\left(-\frac12x^{-3/2}\ln x+x^{-1/2}\cdot\frac1x\right)=3x^{-3/2}\left(1-\frac{\ln x}2\right)\)。""",
r"""\(g''=3\left[-\frac32x^{-5/2}\left(1-\frac{\ln x}2\right)+x^{-3/2}\left(-\frac1{2x}\right)\right]=3x^{-5/2}\left(\frac34\ln x-2\right)\)。""",
r"""\(g''=0\iff\ln x=\frac83\)，且兩側變號。答 \(\boxed{x=e^{8/3}}\)。"""]),
P("T112-5","ntu112","5",R,"t4",r"""求 \(f\) 使 \(\displaystyle\int_{\sqrt x}^4\frac{f(t^2)}{\ln t}dt=e^{(x-16)^2}-\frac x{16}\)，\(x>1\)。""",[
r"""對 \(x\) 微分。左邊是 \(-\int_4^{\sqrt x}\)，由 FTC＋連鎖律：\(-\frac{f((\sqrt x)^2)}{\ln\sqrt x}\cdot\frac{d\sqrt x}{dx}=-\frac{f(x)}{\frac12\ln x}\cdot\frac1{2\sqrt x}=-\frac{f(x)}{\sqrt x\ln x}\)。""",
r"""右邊：\(e^{(x-16)^2}\cdot2(x-16)-\frac1{16}\)。""",
r"""\(f(x)=\sqrt x\ln x\left(\frac1{16}-2(x-16)e^{(x-16)^2}\right)\)。（檢查：\(x=16\) 時兩邊都為 0，題目自洽。）"""]),
P("T112-6","ntu112","6",R,"t5",r"""曲線 \(y=\dfrac1{\sqrt x(\sqrt x+1)}\) 下方、\(x=1\) 到 \(4\) 的區域繞 \(x\) 軸旋轉的體積。""",[
r"""\(V=\pi\int_1^4\frac{dx}{x(\sqrt x+1)^2}\)。令 \(u=\sqrt x\)，\(x=u^2\)，\(dx=2u\,du\)：\(2\pi\int_1^2\frac{du}{u(u+1)^2}\)。""",
r"""部分分式：\(\frac1{u(u+1)^2}=\frac1u-\frac1{u+1}-\frac1{(u+1)^2}\)。反導函數 \(\ln u-\ln(u+1)+\frac1{u+1}\)。""",
r"""\(\left[\ln2-\ln3+\frac13\right]-\left[0-\ln2+\frac12\right]=\ln\frac43-\frac16\)。\(V=\boxed{2\pi\ln\frac43-\frac\pi3}\)。"""]),
P("T112-7","ntu112","7",R,"t4",r"""判斷 \(\displaystyle\int_2^\infty\frac{dx}{x(x^2-1)^{3/2}}\) 是否收斂，若收斂求值。""",[
r"""大 \(x\) 時被積函數 \(\sim x^{-4}\)，由比較審斂法收斂。""",
r"""\(x=\sec\theta\)，\(dx=\sec\theta\tan\theta\,d\theta\)，\((x^2-1)^{3/2}=\tan^3\theta\)：被積函數化為 \(\cot^2\theta=\csc^2\theta-1\)，\(\theta:\frac\pi3\to\frac\pi2\)。""",
r"""\([-\cot\theta-\theta]_{\pi/3}^{\pi/2}=-\frac\pi2+\frac1{\sqrt3}+\frac\pi3=\boxed{\frac1{\sqrt3}-\frac\pi6}\approx0.0538\)。"""]),
P("T112-8","ntu112","8",R,"t7",r"""求曲面 \(\sqrt x+\sqrt{8y}+\sqrt{27z}=14\) 上離原點最近的點。""",[
r"""最小化距離平方 \(F=x^2+y^2+z^2\)，限制 \(G=\sqrt x+\sqrt8\sqrt y+\sqrt{27}\sqrt z=14\)（\(x,y,z\ge0\)）。曲面在第一卦限、往外無界，\(F\) 在其上有最小值。""",
r"""拉格朗日 \(\nabla F=\lambda\nabla G\)：\(2x=\frac{\lambda}{2\sqrt x}\)、\(2y=\frac{\sqrt8\lambda}{2\sqrt y}\)、\(2z=\frac{\sqrt{27}\lambda}{2\sqrt z}\)，即 \(x^{3/2}=\frac\lambda4\)、\(y^{3/2}=\frac{\sqrt8\lambda}4\)、\(z^{3/2}=\frac{\sqrt{27}\lambda}4\)。""",
r"""相除：\(\frac yx=(\sqrt8)^{2/3}=2\)，\(\frac zx=(\sqrt{27})^{2/3}=3\)。令 \(x=s,y=2s,z=3s\)：\(\sqrt s+\sqrt{16s}+\sqrt{81s}=14\sqrt s=14\Rightarrow s=1\)。""",
r"""最近點 \(\boxed{(1,2,3)}\)，距離 \(\sqrt{14}\)。（邊界 \(x=0\) 等情形：例如只用 \(z\)，\(z=\frac{196}{27}\)，距離約 7.26，較遠；數值最小化驗證 \((1,2,3)\)。）"""]),
P("T112-9","ntu112","9",R,"t7",r"""計算 \(\displaystyle\int_0^2\int_0^{\sqrt{4-x^2}}\int_{2-\sqrt{4-x^2-y^2}}^{2+\sqrt{4-x^2-y^2}}\sqrt{x^2+y^2+z^2}\,dz\,dy\,dx\)。""",[
r"""區域是球 \(x^2+y^2+(z-2)^2\le4\) 在 \(x,y\ge0\) 的四分之一。球座標下該球為 \(\rho\le4\cos\varphi\)（由 \(\rho^2=4\rho\cos\varphi\)），\(\varphi\in[0,\frac\pi2]\)，\(\theta\in[0,\frac\pi2]\)。""",
r"""\(\int_0^{\pi/2}d\theta\int_0^{\pi/2}\sin\varphi\int_0^{4\cos\varphi}\rho^3d\rho\,d\varphi=\frac\pi2\int_0^{\pi/2}64\cos^4\varphi\sin\varphi\,d\varphi=\frac\pi2\cdot\frac{64}5=\boxed{\frac{32\pi}5}\)。"""]),
P("T112-10","ntu112","10",B,"t5",r"""解初值問題 \(x\frac{dy}{dx}=3x^2-2y\)，\(y(1)=2\)。""",[
r"""\(xy'+2y=3x^2\)，乘 \(x\)：\(x^2y'+2xy=(x^2y)'=3x^3\)。積分：\(x^2y=\frac34x^4+C\)，\(C=\frac54\)。""",
r"""\(\boxed{y=\frac34x^2+\frac5{4x^2}}\)（\(x>0\)）。"""]),
P("T112-11","ntu112","11",A,"t7",r"""用適當變數變換計算 \(\displaystyle\iint_R\left[\cos\left(\frac{y-x}{y+x}\right)\right]^2dA\)，\(R\) 為頂點 \((2,0),(3,0),(0,3),(0,2)\) 的梯形。""",[
r"""令 \(u=y-x\)、\(v=y+x\)。\(R\)：\(2\le x+y\le3\)、\(x,y\ge0\)，即 \(2\le v\le3\)、\(-v\le u\le v\)。""",
r"""\(\frac{\partial(u,v)}{\partial(x,y)}=\det\begin{pmatrix}-1&1\\1&1\end{pmatrix}=-2\)，所以 \(dA=\frac12du\,dv\)。""",
r"""內層：\(\int_{-v}^v\cos^2\frac uvdu=v\int_{-1}^1\cos^2s\,ds=v\left(1+\frac{\sin2}2\right)\)。外層：\(\frac12\left(1+\frac{\sin2}2\right)\int_2^3v\,dv=\boxed{\frac54+\frac58\sin2}\)。"""]),
P("T112-12","ntu112","12",R,"t3",r"""描繪 \(f(x)=x^{2/3}(12-x)^{1/3}\) 的圖形，標出漸近線、局部極值、增減區間、凹性。""",[
r"""\(f'=\frac23x^{-1/3}(12-x)^{1/3}-\frac13x^{2/3}(12-x)^{-2/3}=\frac{2(12-x)-x}{3x^{1/3}(12-x)^{2/3}}=\frac{8-x}{x^{1/3}(12-x)^{2/3}}\)。臨界點 \(x=8\)（\(f'=0\)）、\(x=0,12\)（\(f'\) 不存在）。""",
r"""符號：\(x<0\) 時 \(f'<0\)；\(0<x<8\) 時 \(>0\)；\(8<x<12\) 與 \(x>12\) 時 \(<0\)。遞增 \((0,8)\)，遞減 \((-\infty,0)\)、\((8,\infty)\)。局部極小 \(f(0)=0\)（尖點），局部極大 \(f(8)=4\sqrt[3]4\)；\(x=12\) 不是極值（鉛直切線）。""",
r"""\(f''=-\frac{32}{x^{4/3}(12-x)^{5/3}}\)（由 \(f'\) 再微分化簡，數值抽驗正確）。\(x<12\)（\(x\neq0\)）時凹向下，\(x>12\) 時凹向上，反曲點 \((12,0)\)。""",
r"""斜漸近線：\(f=-x\left(1-\frac{12}x\right)^{1/3}=-x\left(1-\frac4x+O(x^{-2})\right)=-x+4+O(\frac1x)\)，所以 \(y=-x+4\)（\(x\to\pm\infty\)）。無鉛直漸近線。"""]),
]
