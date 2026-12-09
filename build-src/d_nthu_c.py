# 清華 111–115：積分
from common import P
D = []
G = "研究所程度"
D += [
P("N115-3A","nthu115","3(A)",G,"t4",r"""(5%) 令函數 \(f:[a,b]\to\mathbb R\) 為一連續函數，試證明 \[\int_a^bf(x)\,dx=\int_a^bf(a+b-x)\,dx.\]""",[
r"""\(f\) 連續所以可積；\(u=a+b-x\) 是 \(C^1\) 函數，可用<b>變數變換定理</b>。""",
r"""\(du=-dx\)；\(x=a\to u=b\)，\(x=b\to u=a\)：\[\int_a^bf(a+b-x)dx=\int_b^af(u)(-du)=\int_a^bf(u)du=\int_a^bf(x)dx.\]""",
r"""最後一步：定積分的值與積分變數的名字無關。得證。"""]),
P("N115-3B","nthu115","3(B)",G,"t4",r"""(5%) 利用 (A) 的結果求下列定積分之值：\[\int_0^{\pi/2}\frac{\sin x}{\sin x+\cos x}dx.\]""",[
r"""被積函數在 \([0,\frac\pi2]\) 連續（\(\sin x+\cos x=\sqrt2\sin(x+\frac\pi4)\ge1>0\)），可用 (A)，\(a+b=\frac\pi2\)。""",
r"""令 \(I\) 為所求。由 (A)：\(I=\int_0^{\pi/2}\frac{\cos x}{\cos x+\sin x}dx\)。""",
r"""兩式相加：\(2I=\int_0^{\pi/2}1\,dx=\frac\pi2\)，\(I=\boxed{\frac\pi4}\)。"""]),
P("N115-5","nthu115","5",G,"t4",r"""(10%) 求不定積分 \(\displaystyle\int\tan^3x\,dx\)。""",[
r"""\(\tan^3x=\tan x(\sec^2x-1)\)。""",
r"""\(\int\tan x\sec^2x\,dx\)：令 \(u=\tan x\)，得 \(\frac12\tan^2x\)。\(\int\tan x\,dx=-\ln|\cos x|\)。""",
r"""\[\int\tan^3x\,dx=\frac12\tan^2x+\ln|\cos x|+C.\] 檢查：微分得 \(\tan x\sec^2x-\tan x=\tan^3x\)。"""]),
P("N114-5","nthu114","5",G,"t4",r"""(10%) 假設 \(g:[\frac1{128},\frac12]\to\mathbb R\) 為一連續函數且滿足 \[\int_{1/128}^{x^2/2}g(t)\,dt=x\tan x-\frac18\tan\frac18,\quad x\in[\tfrac18,\tfrac12].\] 試求函數值 \(g(\frac{\pi^2}{72})\)。""",[
r"""\(g\) 連續，由<b>微積分基本定理＋連鎖律</b>，兩邊對 \(x\) 微分：\(g(\frac{x^2}2)\cdot x=\tan x+x\sec^2x\)，所以 \(g(\frac{x^2}2)=\frac{\tan x}x+\sec^2x\)。""",
r"""\(\frac{x^2}2=\frac{\pi^2}{72}\iff x=\frac\pi6\)：\(\tan\frac\pi6=\frac1{\sqrt3}\)，\(\sec^2\frac\pi6=\frac43\)。""",
r"""\[g\!\left(\tfrac{\pi^2}{72}\right)=\frac{1/\sqrt3}{\pi/6}+\frac43=\boxed{\frac43+\frac{2\sqrt3}\pi}\approx2.4360.\]""",
r"""<span class="note">題面筆誤備註：</span>題面把 \(x\) 限定在 \([\frac18,\frac12]\)，只涵蓋 \(\frac{x^2}2\in[\frac1{128},\frac18]\)；但 \(\frac{\pi^2}{72}\approx0.137>\frac18\)（\(\frac\pi6\approx0.524>\frac12\)）。依 \(g\) 的定義域 \([\frac1{128},\frac12]\)，合理範圍應是 \(x\in[\frac18,1]\)。判斷為題面筆誤，上面答案依出題意圖。"""]),
P("N114-7","nthu114","7",G,"t4",r"""(10%) 求不定積分：\(\displaystyle\int e^x\left(\ln x+\frac2{x^3}\right)dx\)。（提示：利用分部積分計算 \(\int e^x\ln x\,dx\)。）""",[
r"""（\(x>0\)。）\(\int\frac{e^x}x dx\) 不是初等函數，策略是讓它在各段分部積分中互相抵銷。""",
r"""\(\int e^x\ln x\,dx=e^x\ln x-\int\frac{e^x}xdx\)。<br>\(\int\frac{e^x}{x^2}dx=-\frac{e^x}x+\int\frac{e^x}xdx\)。<br>\(\int\frac{2e^x}{x^3}dx=-\frac{e^x}{x^2}+\int\frac{e^x}{x^2}dx=-\frac{e^x}{x^2}-\frac{e^x}x+\int\frac{e^x}xdx\)。""",
r"""第一式與第三式相加，\(\int\frac{e^x}x\) 抵銷：\[\int e^x\left(\ln x+\frac2{x^3}\right)dx=e^x\left(\ln x-\frac1x-\frac1{x^2}\right)+C.\]""",
r"""檢查：微分得 \(e^x(\ln x-\frac1x-\frac1{x^2})+e^x(\frac1x+\frac1{x^2}+\frac2{x^3})=e^x(\ln x+\frac2{x^3})\)。"""]),
P("N112-5","nthu112","5",G,"t4",r"""(15%) 計算下列不定積分：\(\displaystyle\int\frac{1}{x^4+4}dx\)。""",[
r"""因式分解（Sophie Germain 恆等式）：\(x^4+4=(x^2+2)^2-(2x)^2=(x^2+2x+2)(x^2-2x+2)\)，兩因子判別式皆負，不可再分。""",
r"""被積函數為偶函數，設 \(\frac1{x^4+4}=\frac{Ax+B}{x^2+2x+2}+\frac{-Ax+B}{x^2-2x+2}\)。通分後分子 \(=(-4A+2B)x^2+4B=1\)，所以 \(B=\frac14\)，\(A=\frac18\)：\[\frac1{x^4+4}=\frac18\left[\frac{x+2}{x^2+2x+2}-\frac{x-2}{x^2-2x+2}\right].\]""",
r"""\(\int\frac{x+2}{x^2+2x+2}dx=\frac12\ln(x^2+2x+2)+\arctan(x+1)\)（分子 \(=\frac12(2x+2)+1\)，分母 \(=(x+1)^2+1\)）；<br>\(\int\frac{x-2}{x^2-2x+2}dx=\frac12\ln(x^2-2x+2)-\arctan(x-1)\)。""",
r"""\[\int\frac{dx}{x^4+4}=\frac1{16}\ln\frac{x^2+2x+2}{x^2-2x+2}+\frac18\big[\arctan(x+1)+\arctan(x-1)\big]+C.\] 數值微分在 \(x=0.7\)、\(x=-1.3\) 檢驗，與 \(\frac1{x^4+4}\) 吻合。"""]),
P("N111-5A","nthu111","5(A)",G,"t4",r"""(7%) 計算下列定積分值：\(\displaystyle\int_0^{\sqrt3/6}\frac{1}{\frac14+x^2}dx\)。""",[
r"""\(\int\frac{dx}{a^2+x^2}=\frac1a\arctan\frac xa\)，\(a=\frac12\)：原式 \(=\left[2\arctan(2x)\right]_0^{\sqrt3/6}=2\arctan\frac1{\sqrt3}=2\cdot\frac\pi6=\boxed{\frac\pi3}\)。"""]),
P("N111-5B","nthu111","5(B)",G,"t4",r"""(8%) 計算下列定積分值：\(\displaystyle\int_0^{\pi/2}\frac{\sin^4x}{\sin^4x+\cos^4x}dx\)。""",[
r"""分母 \(\sin^4x+\cos^4x=1-\frac12\sin^22x\ge\frac12>0\)，被積函數連續，可用 115-3(A) 的性質（\(a+b=\frac\pi2\)）。""",
r"""令 \(J\) 為所求，以 \(x\mapsto\frac\pi2-x\)：\(J=\int_0^{\pi/2}\frac{\cos^4x}{\cos^4x+\sin^4x}dx\)。相加：\(2J=\frac\pi2\)，\(J=\boxed{\frac\pi4}\)。""",
r"""（與 115 年第 3 題是同一個技巧。）"""]),
]
