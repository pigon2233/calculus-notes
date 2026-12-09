# 清華 111–115：多變數
from common import P
D = []
G = "研究所程度"
D += [
P("N115-7","nthu115","7",G,"t7",r"""(10%) 求二變數函數 \(f(x,y)=x^3-3x+3xy^2\) 之相對極大值 (Local Maximum)、相對極小值 (Local Minimum) 與鞍點 (Saddle Point)。""",[
r"""\(f_x=3x^2-3+3y^2\)，\(f_y=6xy\)。\(f_y=0\Rightarrow x=0\) 或 \(y=0\)。\(x=0\)：\(y=\pm1\)；\(y=0\)：\(x=\pm1\)。臨界點 \((\pm1,0)\)、\((0,\pm1)\)。""",
r"""\(f_{xx}=6x\)，\(f_{xy}=6y\)，\(f_{yy}=6x\)，\(D=36(x^2-y^2)\)。""",
r"""\((1,0)\)：\(D=36>0\)，\(f_{xx}>0\) ⇒ 相對極小 \(-2\)。<br>\((-1,0)\)：\(D>0\)，\(f_{xx}<0\) ⇒ 相對極大 \(2\)。<br>\((0,\pm1)\)：\(D=-36<0\) ⇒ 鞍點（\(f=0\)）。""",
r"""（<b>二階偏導判別法</b>。這些只是相對極值：\(f(x,0)=x^3-3x\) 無界，沒有全域極值。）"""]),
P("N115-8","nthu115","8",G,"t7",r"""(10%) 令 \(a>0\)，計算下列三重積分值：\[\int_{-a}^{a}\int_{-\sqrt{a^2-y^2}}^{\sqrt{a^2-y^2}}\int_{-\sqrt{a^2-x^2-y^2}}^{\sqrt{a^2-x^2-y^2}}(x^2z+y^2z+z^3)\,dz\,dx\,dy.\]""",[
r"""積分區域是球 \(x^2+y^2+z^2\le a^2\)；被積函數 \(=z(x^2+y^2+z^2)\)。""",
r"""最內層 \(z\) 的區間 \([-s,s]\) 對 0 對稱，而被積函數是 \(z\) 的奇函數，所以內層積分為 0（Fubini 定理下逐層計算）。""",
r"""答：\(\boxed0\)。"""]),
P("N115-9","nthu115","9",G,"t7",r"""(5%) 計算線積分 \(\displaystyle\int_Cx^2dx+y^2dy\)，其中 \(C\) 為位於第一象限連接起點 \((3,0)\)、終點 \((0,3)\)、半徑為 3 的四分之一圓弧線。""",[
r"""\(\vec F=(x^2,y^2)\) 在 \(\mathbb R^2\) 為 \(C^1\)，位勢函數 \(\varphi=\frac{x^3+y^3}3\)（\(\nabla\varphi=\vec F\)）。""",
r"""<b>線積分基本定理</b>：\(\varphi(0,3)-\varphi(3,0)=9-9=\boxed0\)。""",
r"""參數化驗算：\(x=3\cos t\)，\(y=3\sin t\)：\(27\int_0^{\pi/2}(-\cos^2t\sin t+\sin^2t\cos t)dt=27\left(-\frac13+\frac13\right)=0\)。"""]),
P("N114-4","nthu114","4",G,"t7",r"""(10%) 令 \(f(x,y,z)=xyz\)。利用拉格朗日乘值法 (Method of Lagrange Multipliers) 求函數 \(f\) 在限制條件 \(xy+2xz+2yz=12\) 下之最大值。""",[
r"""<span class="note">歧義備註：</span>題面沒寫 \(x,y,z>0\)。若允許任意實數，取 \(x=y=t\)、\(z=\frac{12-t^2}{4t}\)，\(xyz=\frac{t(12-t^2)}4\to+\infty\)（\(t\to-\infty\)），沒有最大值。所以應理解為 \(x,y,z>0\)（長方體情境）。""",
r"""\(\nabla f=\lambda\nabla g\)：\(yz=\lambda(y+2z)\)，\(xz=\lambda(x+2z)\)，\(xy=\lambda(2x+2y)\)。\(yz>0\Rightarrow\lambda\neq0\)。""",
r"""第一式乘 \(x\)、第二式乘 \(y\)：\(\lambda(xy+2xz)=\lambda(xy+2yz)\Rightarrow x=y\)。第一式乘 \(x\)、第三式乘 \(z\)：\(xy+2xz=2xz+2yz\Rightarrow x=2z\)。""",
r"""代入：\(12z^2=12\Rightarrow z=1\)，\(x=y=2\)，\(f=4\)。""",
r"""確為最大（算幾不等式）：\(12=xy+2xz+2yz\ge3\sqrt[3]{4x^2y^2z^2}\Rightarrow xyz\le4\)，等號於 \((2,2,1)\)。答：最大值 \(\boxed4\)。"""]),
P("N114-9","nthu114","9",G,"t7",r"""(10%) 令 \(R\) 是 \(xy\)-座標平面上四頂點為 \((1,0),(1,1),(2,2),(2,0)\) 之梯形。計算 \[\iint_Ry\sin\!\left(\frac\pi2x^3\right)dA.\]""",[
r"""\(R=\{1\le x\le2,\ 0\le y\le x\}\)。先對 \(y\) 積分（\(\sin(\frac\pi2x^3)\) 對 \(x\) 沒有初等反導函數）：\(\int_1^2\frac{x^2}2\sin\frac{\pi x^3}2dx\)。""",
r"""令 \(u=\frac{\pi x^3}2\)，\(du=\frac{3\pi}2x^2dx\)，\(u:\frac\pi2\to4\pi\)：\(\frac1{3\pi}\int_{\pi/2}^{4\pi}\sin u\,du=\frac1{3\pi}(-1-0)=\boxed{-\frac1{3\pi}}\)。數值二重積分驗證一致。"""]),
P("N112-8A","nthu112","8(A)",G,"t7",r"""(5%) 給定 \(\mathbb R^3\) 中的向量 \(\vec a=(1,0,\sqrt3)\)，\(\vec b=(0,0,1)\)，\(\vec c=(-2,3,4)\)，\(\vec d=(3,-1,1)\)。(A) 求 \(\vec a\) 與 \(\vec b\) 的夾角。""",[
r"""\(\cos\theta=\frac{\vec a\cdot\vec b}{|\vec a||\vec b|}=\frac{\sqrt3}{2}\)，\(\theta\in[0,\pi]\Rightarrow\theta=\boxed{\frac\pi6}\)。"""]),
P("N112-8B","nthu112","8(B)",G,"t7",r"""(5%) 同上，(B) 求 \(\vec a\times(\vec c\times\vec d)\)。""",[
r"""\(\vec c\times\vec d=(3\cdot1-4\cdot(-1),\ 4\cdot3-(-2)\cdot1,\ (-2)(-1)-3\cdot3)=(7,14,-7)\)。""",
r"""\(\vec a\times(7,14,-7)=(0-14\sqrt3,\ 7\sqrt3+7,\ 14-0)=\boxed{(-14\sqrt3,\ 7+7\sqrt3,\ 14)}\)。""",
r"""以 \(\vec a\times(\vec c\times\vec d)=\vec c(\vec a\cdot\vec d)-\vec d(\vec a\cdot\vec c)\) 驗算：\(\vec a\cdot\vec d=3+\sqrt3\)，\(\vec a\cdot\vec c=-2+4\sqrt3\)，三個分量一致。"""]),
P("N112-9","nthu112","9",G,"t7",r"""(10%) 計算 \(\displaystyle\iint_\Omega xy^2\sqrt{x^2+y^2}\,dA\)，其中 \(\Omega\) 為圓 \(x^2+y^2=3\) 與直線 \(x-y=0\) 及 \(y\)-軸在第一象限圍成的平面區域。""",[
r"""極座標：\(\theta\in[\frac\pi4,\frac\pi2]\)，\(r\in[0,\sqrt3]\)；被積函數乘 \(r\) 得 \(r^5\cos\theta\sin^2\theta\)。""",
r"""\(\int_0^{\sqrt3}r^5dr=\frac92\)，\(\int_{\pi/4}^{\pi/2}\cos\theta\sin^2\theta\,d\theta=\frac{1-(\sqrt2/2)^3}3=\frac{4-\sqrt2}{12}\)。""",
r"""答：\(\boxed{\frac{12-3\sqrt2}8}\approx0.9697\)。數值驗證一致。"""]),
P("N111-9","nthu111","9",G,"t7",r"""(10%) 給定 \(f(x,y)=\sin\!\left(\dfrac{2\pi e^{x^2y}}{\sqrt{x^2+y^2+3}}\right)\)，求一階偏導數 \(f_x(1,0)\)。""",[
r"""只對 \(x\) 微分，可先代 \(y=0\)：\(f(x,0)=\sin\frac{2\pi}{\sqrt{x^2+3}}\)。""",
r"""\(\frac{d}{dx}=\cos\frac{2\pi}{\sqrt{x^2+3}}\cdot2\pi\cdot\left(-\frac{x}{(x^2+3)^{3/2}}\right)\)。代 \(x=1\)：\(\cos\pi\cdot2\pi\cdot(-\frac18)=\boxed{\frac\pi4}\)。數值驗證一致。"""]),
P("N111-10","nthu111","10",G,"t7",r"""(10%) 計算三重積分 \[\int_{-2}^2\int_{-\sqrt{4-x^2}}^{\sqrt{4-x^2}}\int_{\sqrt{x^2+y^2}}^2(x^2+y^2)\,dz\,dy\,dx.\]""",[
r"""區域：\(x^2+y^2\le4\)、\(\sqrt{x^2+y^2}\le z\le2\)，即圓錐 \(z=r\) 與平面 \(z=2\) 之間的實心錐體。""",
r"""<b>圓柱座標</b>，\(dV=r\,dz\,dr\,d\theta\)：\(\int_0^{2\pi}\int_0^2\int_r^2r^3dz\,dr\,d\theta=2\pi\int_0^2r^3(2-r)dr=2\pi\left(8-\frac{32}5\right)=\boxed{\frac{16\pi}5}\)。數值驗證一致。"""]),
]
