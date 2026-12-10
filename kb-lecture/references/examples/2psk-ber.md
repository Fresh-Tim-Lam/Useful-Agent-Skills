```yaml
id: dc.7.1-T1
statement: 2PSK 在 AWGN、等概、最佳门限下的误码率只由每比特能量与噪声功率谱密度之比决定：P_b=Q(√(2E_b/N_0))
formal: P_b=Q(√(2E_b/N_0))
mode: M1
kind: 定理
strength: T
mastery: 2
depends_on: []
applies_when: 二进制等概；两个发送波形互为相反数；AWGN；理想同步；无码间串扰；最佳门限
fails_when: 衰落或脉冲噪声；发送不等概；有码间串扰；载波相位误差；非相干检测
source: 数字通信原理标准结论（示例，课件版次待核对）
```

## 【dc.7.1-T1】2PSK 在 AWGN、等概、最佳门限下的误码率只由每比特能量与噪声功率谱密度之比决定：P_b=Q(√(2E_b/N_0))

### ① 用途与触发

这条解决：**给定每比特能量和噪声强度，2PSK 的误比特率是多少。**

比较调制方式、算链路预算、判断“再加功率还有没有用”，都要回到这条。它是 2PSK 性能的门户结论。

### ② 前提

| 编号 | 内容（逐字） | 知识库 | 边类型 | 用在哪一步 |
|---|---|---|---|---|
| A1 | “二进制发送，两个假设等概：\(P(s_1)=P(s_0)=1/2\)。” | 无（本讲引入） | assumes | ④-4、④-7 |
| A2 | “两个发送波形互为相反数：\(s_1(t)=-s_0(t)\)。” | 无（本讲引入） | assumes | ④-1、④-7 |
| A3 | “噪声 \(n(t)\) 是零均值加性白高斯噪声，自相关 \(\mathbb E[n(t)n(t+\tau)]=\frac{N_0}{2}\delta(\tau)\)。” | 无（本讲引入） | assumes | ④-3 |
| A4 | “接收端理想同步；取样时刻只含当前符号，无码间串扰。” | 无（本讲引入） | assumes | ④-2 |
| A5 | “基函数 \(\varphi(t)\) 是单位能量实函数：\(\int_0^T\varphi^2(t)\,dt=1\)，且 \(s_i(t)=a_i\varphi(t)\)。” | 无（本讲引入） | assumes | ④-1、④-2 |
| A6 | “\(Q(x)=\int_x^\infty\frac{1}{\sqrt{2\pi}}e^{-u^2/2}\,du\)，且 \(Q(x)\) 单调递减。” | 无（本讲定义） | assumes | ④-6 |
| A7 | “等概时最大似然判决为：选择使 \(f(r\mid s_i)\) 更大的 \(i\)。” | 无（本讲引入） | assumes | ④-4 |
| A8 | “接收信号模型：\(x(t)=s_i(t)+n(t)\)。” | 无（本讲引入） | assumes | ④-2、④-5 |
| A9 | “零均值高斯过程在确定性函数上的积分，仍是零均值高斯随机变量。” | 无（本讲引入） | assumes | ④-3 |
| A10 | “\(\int f(t)\delta(t-u)\,dt=f(u)\)。” | 无（本讲引入） | assumes | ④-3 |

**难在哪：** 难在把“噪声功率谱密度 \(N_0/2\)”变成“判决变量上的方差 \(N_0/2\)”，而不是直接把 \(N_0\) 当方差。

### ③ 符号表

| 符号 | 定义 | 取值域 | 量纲 | 随机性 |
|---|---|---|---|---|
| \(E_b\) | 每比特能量 | \(E_b>0\) | 焦耳 | 确定 |
| \(N_0\) | 单边噪声功率谱密度 | \(N_0>0\) | 瓦/赫兹 | 确定 |
| \(s_i(t)\) | 第 \(i\) 个发送波形，\(i=0,1\) | 能量有限 | 电压 | 确定 |
| \(\varphi(t)\) | 单位能量基函数 | \(\int_0^T\varphi^2dt=1\) | 1/\(\sqrt{\text{秒}}\) | 确定 |
| \(a_i\) | \(s_i\) 在 \(\varphi\) 上的坐标 | 实数 | 电压·\(\sqrt{\text{秒}}\) | 确定 |
| \(n(t)\) | 信道白高斯噪声 | 零均值 | 电压 | 随机过程 |
| \(r\) | 取样判决变量 | 实数 | 电压 | 随机变量 |
| \(n\) | 噪声在 \(\varphi\) 上的投影 | 实数 | 电压 | 随机变量 |
| \(\sigma^2\) | \(n\) 的方差 | \(\sigma^2>0\) | 电压² | 确定 |
| \(P_b\) | 平均误比特率 | \([0,1]\) | 无量纲 | 确定 |

### ④ 证明

**④-1 把两个波形写成同一基函数上的相反坐标。**

使用前件：  
A5：“\(\varphi(t)\) 是单位能量实函数：\(\int_0^T\varphi^2(t)\,dt=1\)，且 \(s_i(t)=a_i\varphi(t)\)。”  
A2：“两个发送波形互为相反数：\(s_1(t)=-s_0(t)\)。”

由 A5，设  
\[
s_1(t)=a_1\varphi(t),\qquad s_0(t)=a_0\varphi(t).
\]
发送 \(s_1\) 时的能量为  
\[
E_b=\int_0^T s_1^2(t)\,dt
=a_1^2\int_0^T\varphi^2(t)\,dt
=a_1^2.
\]
取 \(a_1=+\sqrt{E_b}\)。由 A2，  
\[
s_0(t)=-s_1(t)=-\sqrt{E_b}\,\varphi(t),
\]
所以  
\[
a_0=-\sqrt{E_b}.
\]
于是  
\[
s_1(t)=+\sqrt{E_b}\,\varphi(t),\qquad
s_0(t)=-\sqrt{E_b}\,\varphi(t).
\]

**④-2 求取样判决变量 \(r\)。**

使用前件：  
A8：“接收信号模型：\(x(t)=s_i(t)+n(t)\)。”  
A4：“接收端理想同步；取样时刻只含当前符号，无码间串扰。”  
A5：“\(\varphi(t)\) 是单位能量实函数：\(\int_0^T\varphi^2(t)\,dt=1\)，且 \(s_i(t)=a_i\varphi(t)\)。”

在取样时刻把 \(x(t)\) 投影到 \(\varphi(t)\)：  
\[
r=\int_0^T x(t)\varphi(t)\,dt
=\int_0^T\bigl(s_i(t)+n(t)\bigr)\varphi(t)\,dt.
\]
由积分线性：  
\[
r=\int_0^T s_i(t)\varphi(t)\,dt
+\int_0^T n(t)\varphi(t)\,dt.
\]
由 A5，\(s_i(t)=a_i\varphi(t)\)，所以  
\[
\int_0^T s_i(t)\varphi(t)\,dt
=a_i\int_0^T\varphi^2(t)\,dt
=a_i.
\]
令  
\[
n=\int_0^T n(t)\varphi(t)\,dt.
\]
于是  
\[
r=a_i+n.
\]
代入 ④-1 的 \(a_1=+\sqrt{E_b}\)、\(a_0=-\sqrt{E_b}\)：  
\[
r=
\begin{cases}
+\sqrt{E_b}+n,& s_1\text{ 发送},\\
-\sqrt{E_b}+n,& s_0\text{ 发送}.
\end{cases}
\]

**④-3 求 \(n\) 的分布。**

使用前件：  
A3：“噪声 \(n(t)\) 是零均值加性白高斯噪声，自相关 \(\mathbb E[n(t)n(t+\tau)]=\frac{N_0}{2}\delta(\tau)\)。”  
A9：“零均值高斯过程在确定性函数上的积分，仍是零均值高斯随机变量。”  
A10：“\(\int f(t)\delta(t-u)\,dt=f(u)\)。”  
以及 ④-2 的定义：“\(n=\int_0^T n(t)\varphi(t)\,dt\)。”

由 A9，\(n\) 是高斯随机变量。求均值：  
\[
\mathbb E[n]
=\mathbb E\left[\int_0^T n(t)\varphi(t)\,dt\right]
=\int_0^T\mathbb E[n(t)]\varphi(t)\,dt.
\]
由 A3，\(\mathbb E[n(t)]=0\)，所以  
\[
\mathbb E[n]=0.
\]
求方差：  
\[
\mathbb E[n^2]
=\mathbb E\left[\int_0^T n(t)\varphi(t)\,dt
\int_0^T n(u)\varphi(u)\,du\right].
\]
把两个积分写成二重积分：  
\[
\mathbb E[n^2]
=\int_0^T\!\!\int_0^T
\mathbb E[n(t)n(u)]\,
\varphi(t)\varphi(u)\,dt\,du.
\]
由 A3，\(\mathbb E[n(t)n(u)]=\frac{N_0}{2}\delta(t-u)\)，所以  
\[
\mathbb E[n^2]
=\frac{N_0}{2}
\int_0^T\!\!\int_0^T
\delta(t-u)\varphi(t)\varphi(u)\,dt\,du.
\]
由 A10，先对 \(t\) 积分：  
\[
\int_0^T\delta(t-u)\varphi(t)\,dt=\varphi(u).
\]
于是  
\[
\mathbb E[n^2]
=\frac{N_0}{2}\int_0^T\varphi(u)\varphi(u)\,du
=\frac{N_0}{2}\int_0^T\varphi^2(u)\,du.
\]
由 A5，\(\int_0^T\varphi^2=1\)，所以  
\[
\mathbb E[n^2]=\frac{N_0}{2}.
\]
因此  
\[
n\sim\mathcal N\!\left(0,\frac{N_0}{2}\right),
\qquad \sigma^2=\frac{N_0}{2}.
\]

**④-4 求最佳判决门限。**

使用前件：  
A1：“二进制发送，两个假设等概：\(P(s_1)=P(s_0)=1/2\)。”  
A3：“噪声 \(n(t)\) 是零均值加性白高斯噪声，自相关 \(\mathbb E[n(t)n(t+\tau)]=\frac{N_0}{2}\delta(\tau)\)。”  
A7：“等概时最大似然判决为：选择使 \(f(r\mid s_i)\) 更大的 \(i\)。”  
以及 ④-3 的结论：“\(n\sim\mathcal N(0,\sigma^2)\)，\(\sigma^2=N_0/2\)。”

由 ④-3，\(n\) 是零均值高斯变量，方差 \(\sigma^2\)。在 \(s_1\) 发送时，\(r=\sqrt{E_b}+n\)，所以  
\[
f(r\mid s_1)
=\frac{1}{\sqrt{2\pi\sigma^2}}
\exp\!\left[-\frac{(r-\sqrt{E_b})^2}{2\sigma^2}\right].
\]
在 \(s_0\) 发送时，\(r=-\sqrt{E_b}+n\)，所以  
\[
f(r\mid s_0)
=\frac{1}{\sqrt{2\pi\sigma^2}}
\exp\!\left[-\frac{(r+\sqrt{E_b})^2}{2\sigma^2}\right].
\]
两式相除：  
\[
\frac{f(r\mid s_1)}{f(r\mid s_0)}
=\exp\!\left[
-\frac{(r-\sqrt{E_b})^2}{2\sigma^2}
+\frac{(r+\sqrt{E_b})^2}{2\sigma^2}
\right].
\]
展开平方：  
\[
(r+\sqrt{E_b})^2-(r-\sqrt{E_b})^2
=(r^2+2r\sqrt{E_b}+E_b)-(r^2-2r\sqrt{E_b}+E_b)
=4r\sqrt{E_b}.
\]
所以  
\[
\frac{f(r\mid s_1)}{f(r\mid s_0)}
=\exp\!\left(\frac{4r\sqrt{E_b}}{2\sigma^2}\right)
=\exp\!\left(\frac{2r\sqrt{E_b}}{\sigma^2}\right).
\]
指数函数单调递增，因此  
\[
\frac{f(r\mid s_1)}{f(r\mid s_0)}>1
\iff r>0.
\]
由 A7，判决规则为：  
\[
r>0\Rightarrow \text{判 }s_1,\qquad
r<0\Rightarrow \text{判 }s_0.
\]
门限是 \(0\)。

**④-5 求发送 \(s_1\) 时的错误概率。**

使用前件：  
A8：“接收信号模型：\(x(t)=s_i(t)+n(t)\)。”  
④-4 的判决规则：“\(r<0\Rightarrow \text{判 }s_0\)。”  
④-3 的结论：“\(n\sim\mathcal N(0,N_0/2)\)。”

发送 \(s_1\) 时，由 ④-2：  
\[
r=\sqrt{E_b}+n.
\]
判错当且仅当  
\[
r<0.
\]
代入 \(r\)：  
\[
\sqrt{E_b}+n<0
\iff n<-\sqrt{E_b}.
\]
因此  
\[
P(\text{错}\mid s_1)
=P(n<-\sqrt{E_b}\mid s_1).
\]

**④-6 把概率化成 \(Q\) 函数。**

使用前件：  
④-3 的结论：“\(n\sim\mathcal N(0,N_0/2)\)，即均值 \(0\)、标准差 \(\sigma=\sqrt{N_0/2}\)。”  
A6：“\(Q(x)=\int_x^\infty\frac{1}{\sqrt{2\pi}}e^{-u^2/2}\,du\)，且 \(Q(x)\) 单调递减。”

由 ④-3，令  
\[
z=\frac{n}{\sigma}.
\]
因为 \(n\) 是均值 \(0\)、标准差 \(\sigma\) 的高斯变量，所以 \(z\sim\mathcal N(0,1)\)。  
由 ④-5：  
\[
P(n<-\sqrt{E_b})
=P\!\left(\frac{n}{\sigma}<-\frac{\sqrt{E_b}}{\sigma}\right)
=P\!\left(z<-\frac{\sqrt{E_b}}{\sigma}\right).
\]
而  
\[
\frac{\sqrt{E_b}}{\sigma}
=\frac{\sqrt{E_b}}{\sqrt{N_0/2}}
=\sqrt{\frac{2E_b}{N_0}}.
\]
所以  
\[
P(n<-\sqrt{E_b})
=Q\!\left(\sqrt{\frac{2E_b}{N_0}}\right).
\]
即  
\[
P(\text{错}\mid s_1)
=Q\!\left(\sqrt{\frac{2E_b}{N_0}}\right).
\]

**④-7 求发送 \(s_0\) 时的错误概率，并取平均。**

使用前件：  
A1：“二进制发送，两个假设等概：\(P(s_1)=P(s_0)=1/2\)。”  
A2：“两个发送波形互为相反数：\(s_1(t)=-s_0(t)\)。”  
④-6 的结论：“\(P(\text{错}\mid s_1)=Q(\sqrt{2E_b/N_0})\)。”

发送 \(s_0\) 时，由 ④-2：  
\[
r=-\sqrt{E_b}+n.
\]
判错当且仅当  
\[
r>0
\iff -\sqrt{E_b}+n>0
\iff n>\sqrt{E_b}.
\]
由于 \(n\) 的分布关于 \(0\) 对称，  
\[
P(n>\sqrt{E_b})=P(n<-\sqrt{E_b}).
\]
由 ④-6，  
\[
P(\text{错}\mid s_0)
=Q\!\left(\sqrt{\frac{2E_b}{N_0}}\right).
\]
由 A1，两种发送各占 \(1/2\)，所以  
\[
P_b
=\frac12P(\text{错}\mid s_1)
+\frac12P(\text{错}\mid s_0)
=Q\!\left(\sqrt{\frac{2E_b}{N_0}}\right).
\]

### ⑤ 边界与失效

| 前提被打破 | 会发生什么 |
|---|---|
| A3 不成立：不是 AWGN，而是衰落或脉冲噪声 | 高斯尾概率不再适用，\(Q(\cdot)\) 公式失效 |
| A1 不成立：两个发送不等概 | 最佳门限不再是 0，④-4 的判决规则要重推 |
| A4 不成立：有码间串扰 | 判决变量混入相邻符号，不能只用单个 \(E_b/N_0\) 描述 |
| 有载波相位误差 | 等效信号能量下降，常出现 \(\cos^2\phi\) 因子，误码率变差 |
| 采用非相干检测 | 不是这条的最大似然接收机，公式不适用 |

### ⑥ 回到命题

2PSK 在 AWGN、等概、最佳门限下的误码率只由每比特能量与噪声功率谱密度之比决定：P_b=Q(√(2E_b/N_0))  
本证最贵的一步是 ④-3：把白噪声投影到单位能量基函数，得到方差 \(N_0/2\)，不是 \(N_0\)。  
一句话记住：**2PSK 的误码率看每比特信噪比 \(E_b/N_0\)，不看峰值功率。**
