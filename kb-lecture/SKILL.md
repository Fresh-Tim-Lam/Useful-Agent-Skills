---
name: kb-lecture
skeleton: v6.2 (T1–T6)
description: Use when 用户要求"讲课/讲解/推导/从头讲/别跳步/四段式/依据清单/符号表/编号步骤/知识库/记笔记/落盘/存讲义"，或需要把已讲内容沉淀成用户侧可检索知识库。用"课堂体"逐条精讲：首尾同句（标题即命题，段末逐字复述）、成立方式分四档（理论T/实验E/经验H/规范S）、零跳步、符号先落地、派生状态不入库；适用于公式密集型课程（数字通信、信号与系统、数学、算法）与论文结论、协议标准、算法表现这类非纯数学知识。
license: 供本工作区内部使用
---

# 课堂体精讲与知识库

> **载入顺序**：先读 [`IDENTITY.md`](IDENTITY.md)（什么时候做、怎么取舍、怎么说话），再读本文件（怎么做、做成什么样）；入库/改库时按 [`MAINTAIN.md`](MAINTAIN.md) 五步走。**人格管触发与取舍，规程管执行与验收。**

## 定位

一个讲解单元 = **一条命题**，不是一段叙述：必须能被单独摘出来、被别的条目按 id 引用、被当作一句话回忆。所以**开头和结尾是同一个句子**，中间是把它建立起来的过程；摘掉上下文读不懂的，是叙述，不是条目。

**成立方式四档**（决定 ④ 写什么）：**T** 理论=演绎有证明→写证明；**E** 实验=有数据可复现→写证据表；**H** 经验=无量化共识→来源清单；**S** 规范=标准/实现规定→出处+版本。细则见 [`references/claims.md`](references/claims.md)、[`references/claim-types.md`](references/claim-types.md)。

## 不变量（违反即返工）

| # | 规则 | 失效条件 |
|---|---|---|
| 1 | **首尾同句**：`## 【id】命题` 与 ⑥ 回到命题逐字相同；中间不得再出现第二个结论段 | 无例外 |
| 2 | **零跳步**：每个等号写中间形态；换元必写代入与雅可比；δ 抽样必写 $\tau=nT$ | 无例外 |
| 3 | **符号先落地**：新符号在动式子**之前**给四件套——对象、定义域、量纲、是否随机 | 上文已定义时写"沿用 §3 符号表" |
| 4 | **工具先列**：外部依据在证明前一次性列入 ②，正文只引编号 | 只用 1 条且不跨段时，可并入正文 |
| 5 | **禁语**：易证 / 显然 / 直接得 / 即得 / 由对称性 / 略 / 知道就行 | 无例外 |
| 6 | **数值带条件**：任何 dB、误码率、门限、区间必附前提 | 无例外 |
| 7 | **派生状态不写**：已学/完备度/域归属/被引用次数一律不落 yaml | 无例外 |
| 8 | **悬空可见**：依赖不在库时必须三处标注（② ⚠️、⑤ 复现、⑥ 说明） | 无例外 |
| 9 | **强度不越级**：`assumes` / `measures` 依赖会封顶本条的强度 | 无例外 |
| 10 | **一类型一骨架**：写前先定 `knowledge_type`（T1–T6），定了就照那套写完，不借别套的节 | 无例外 |
| 11 | **每条先 lead**：标题下、① 前必须有 `> **这个知识点是什么：** …`，一句零基础能读懂 | 无例外 |
| 12 | **学习者六关**：交付前跑“入口/术语/具体对象/机制/数字闭环/自测”；每条末尾必须有 `**自测：**` 与 `**答案：**`（答案=步骤/核对标准） | 无例外 |
| 13 | **依赖表**：lead 先讲知识点、① 展开、**② 开头**放 `> **知识依赖（读之前先核对）：**` 三列表（知识点/来源/完整的阐述：第三列只讲知识点本身，不写本处用法/失效）；库内悬空标待补；② 不重复列同一张表 | 无例外 |
| 14 | **命题与 ① 同域**：`statement` 覆盖的对象必须与 ① 是同一批。① 列了 N 个字段/调用/情形，`statement` 只能定义这 N 个的整体，不得把其中一条的语义抬成整条的名字；`statement` 只讲一条时，① 只留那一条。宽窄不齐即拆成两条，不合并、不改 ① 去迁就标题 | 无例外 |

## 条目骨架：先定类型

**没有通用骨架，也没有「通用主干 + 一节变形」。** 类型只按骨架等价划分，**同一类型下任意两条必须能用完全相同的节序**。六类、每类节序与每节必含项见 [`references/skeletons.md`](references/skeletons.md)。

**类型共六类：T1 命题/推导、T2 定义/规范、T3 算法、T4 协议/机制、T5 证据、T6 取舍。**

| knowledge_type | 类型 | 读者缺什么 | 节数 |
|---|---|---|---|
| T1 | 命题/推导 | 缺「它从哪来、凭什么成立」 | 6 |
| T2 | 定义/规范 | 缺「这个算什么、字段怎么规定」 | 6 |
| T3 | 算法 | 缺「怎么算、为什么算得对」 | 8 |
| T4 | 协议/机制 | 缺「多方怎么交互、出错怎么办」 | 7 |
| T5 | 证据 | 缺「有多少证据、可不可信」 | 6 |
| T6 | 取舍 | 缺「两个都能用，选哪个」 | 6 |

**立项门槛（见 `learning-quality.md` 的验收）**：新类型没有至少一条真实条目跑通，就不写进骨架表；纸面设计不算数。**T1 不拆公理/定理**：同属 T1，差别只在 ④ 的内容与 `warrant_kind`（proof / axiom / assumption）。
**`knowledge_type` 必写**；旧字段 `mode` / `frame` 已迁移，出现即报错，不保留兼容层。
**禁语按类型分**：全局禁语查"显然/易证/由对称性"；T2 另查"顾名思义/基本上算"；T3/T4 另查"大同小异/详见"；T5 查"无需多言"；T6 查"更先进/主流选择"；实现见 `scripts/kbcheck.py` 的 `TYPE_BANNED`。

## 条目头部

```yaml
id: 7.2-L1
statement: 偶校验的伴随式只反映错误位数的奇偶性，因此只能检出奇数位错。
formal: S=w(e) mod 2，即 检出 ⟺ w(e) 为奇数
knowledge_type: T1    # T1–T6，决定用哪套骨架（见 skeletons.md）
kind: 引理            # 定义/引理/定理/例/反例/陷阱/观察/规范
strength: T           # T/E/H/S，省略按 T
mastery: 2            # 1–4
depends_on:           # 纯字符串默认按 proves
  - 7.1-L3
  - {id: 7.4-T1, kind: assumes}
applies_when: 只需检测错误；冗余预算 1 位；不要求定位；单条校验方程
fails_when: 需检偶数位错；需纠错或定位；突发错（相邻位成对翻转）
```

选填：`topic:`、`source:`、`contrast:`、`verified:`、`status:`。`fails_when` 优先写**人会犯的错**（写"以为时不变就是稳定"，不写抽象失效条件；抽象失效放 ⑤）。

**边类型只有三种**：`proves`（演绎，保强度）、`assumes`（假设，封顶）、`measures`（证据，封顶）。

**命名**：条目 id 形如 `7.2-L1`，全库唯一；文件/目录命名与生命周期细则见 [`references/format.md`](references/format.md)、[`references/kb.md`](references/kb.md)、[`references/lifecycle.md`](references/lifecycle.md)。

| 对象 | 规则 |
|---|---|
| 类型码 | D 定义 / L 引理 / T 定理 / E 例 / X 反例 / P 陷阱 / O 观察 / N 规范 |
| knowledge_type | T1–T6（讲解类型，与 id 里的类型码不是一回事） |

## 检索协议

1. 查目标 id **在不在库**——不在即悬空，只能标【待补·X】；2. 查 `mastery`——=1 时先重述一句；3. 查 `applies_when` 是否匹配、`fails_when` 是否命中——命中则**不能用**；4. 按 id 引用，不重述 ④。**跨课程引用走同一条机制**：id 全局唯一即可，不区分学科。掌握程度表见 [`references/kb.md`](references/kb.md)。

## 写法细则

- **先直觉后代数**：给可复述的图像（"门牌号唯一""球不相交""旧连接白建"），再用式子落地。
- **每步有出处**：引 ② 的编号并写前件原句（"使用前件 A3：…"）；两条并用写全。
- **数字验算**：抽象结论后必给可手算的例子。
- **对比即表格**：两种方案/两类失败并排表，每行给机制不给结论。
- **术语中英并给**：误纠（miscorrection）。**缩写首次出现写全**：主引导记录（Master Boot Record，MBR）、文件分配表（File Allocation Table，FAT）；后文再用缩写。
- **主动修错**：显式说明"此处改正，结论是否变"，不许悄悄改。

## 落盘与交付

**未经用户明确同意不得落盘**；"记笔记/记进去/存讲义"即为同意。落盘目录结构、KaTeX 分隔符/heredoc 坑、交付前四指标检查见 [`references/format.md`](references/format.md) 与 [`scripts/README.md`](scripts/README.md)。

交付节奏：① 口头讲一条（一条 = 一个命题），不倾泻整节；② 用户说"记"→ 写新 section → build → chk → kbcheck → 交付；③ 用户说"继续"→ 下一条，承接写 `depends_on` 不写在行文里；④ 用户指某句"不懂"→ 先定位哪个符号没落地，补具象定义 + 逐位重推。

## 文件路由

| 文件 | 装什么 |
|---|---|
| [`IDENTITY.md`](IDENTITY.md) | 我是谁、默认动作、每轮三问、说话方式、契约。先读这个 |
| [`MAINTAIN.md`](MAINTAIN.md) | 维护作业规程：加/改/废五步、五种状况、体检节奏、交付前自问二十二条 |
| [`CHEATSHEET.md`](CHEATSHEET.md) | 一屏速查；上下文吃紧时只读这页 |
| [`references/kb.md`](references/kb.md) | 条目 schema、边类型、检索协议、派生原则、掌握程度、Lean 对照 |
| [`references/skeletons.md`](references/skeletons.md) | 六类骨架 1:1、每节必含项、学习者验收、专属禁语、示例指针 |
| [`references/learning-quality.md`](references/learning-quality.md) | 学习质量七道关、T1–T6 学习者验收、交付前怎么用 |
| [`references/format.md`](references/format.md) | 自查清单、禁语、四段式、命名细则、落盘结构、返工触发 |
| [`references/claims.md`](references/claims.md) | 四档强度、强度继承、不可互通、fails_when 三态 |
| [`references/claim-types.md`](references/claim-types.md) | 八类知识、判据、每类 ④ 模板、学科构成 |
| [`references/lifecycle.md`](references/lifecycle.md) | status 生命周期、拆/合/废/改名、contradicts |
| [`references/evidence.md`](references/evidence.md) | 哪些设计有文献支持、哪些自造、已知争议、引用纪律 |
| [`references/examples.md`](references/examples.md) | 七个验收范例索引（T1–T6 各至少一个） |
| [`scripts/README.md`](scripts/README.md) | 三道闸门、常见坑、回归基线 |
| [`scripts/kbcheck.py`](scripts/kbcheck.py) | 类型节序、依赖悬空、成环、id 重复、强度越级、schema、首尾一致 |
| [`scripts/build.py`](scripts/build.py) | `*_parts/*.html` → 讲义 HTML |
| [`scripts/chk.py`](scripts/chk.py) | 渲染四指标（Chromium 用 `CHROMIUM_BIN` 指定） |
