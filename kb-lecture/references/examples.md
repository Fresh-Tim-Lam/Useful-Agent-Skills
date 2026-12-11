# 八个验收过的范例（T1–T6 全有）

都是用户明确认可的形态。新条目**先定 `knowledge_type`，再照对应范例写**，不另创风格；不同类型不混用节序。

| 文件 | knowledge_type | 演示什么 |
|---|---|---|
| [examples/t1-2psk-ber-theorem.md](examples/t1-2psk-ber-theorem.md) | T1（定理 / proof） | ④ 完整证明：每步引前件原句、代数逐行、⑥ 三行 |
| [examples/t1-awgn-model.md](examples/t1-awgn-model.md) | T1（公理 / axiom） | 与定理**同一套节序**；④ 不写证明，写为什么接受/替换什么/何时不可接受 |
| [examples/t2-tcp-data-offset.md](examples/t2-tcp-data-offset.md) | T2（规范字段） | ① 规范原文 + 字段布局；④ 边界例含临界；③ 备选给真实代价 |
| [examples/t2-linear-modulation.md](examples/t2-linear-modulation.md) | T2（纯定义） | 与字段样本同一套 T2 节序，证明同类型可装「协议字段」与「数学定义」 |
| [examples/t3-ray-sphere.md](examples/t3-ray-sphere.md) | T3（算法） | ② 前提与假设齐全；⑤ 正确性 3 条引理；⑥ 替代方案讲清代价 |
| [examples/t4-tcp-handshake.md](examples/t4-tcp-handshake.md) | T4（协议） | ② 消息与状态表；④ 每类失败写清谁触发重传；⑥ 三次/四次理由合并 |
| [examples/t5-2psk-vs-2fsk-sim.md](examples/t5-2psk-vs-2fsk-sim.md) | T5（证据） | ② 采集设置（seed/样本量）；③ 理论/仿真 BER + 95% CI；④ 效度威胁 |
| [examples/t6-2psk-vs-2dpsk.md](examples/t6-2psk-vs-2dpsk.md) | T6（取舍） | ③ 判据带量纲并编号；④ 对比表填满；⑤ 翻转点用 `10log10(1+T_sync/T_data)` |

## 共同验收标准（真正的判据）

1. **首尾同句**：标题命题与 ⑥ 逐字相同，摘出来就能用。
2. **前提逐字可核对**：② 每条前件写原文（不是编号指代），并标来源（知识库有/无/外部/假设/未知）。
3. **不跳步**：代数一行一行写，判定一步一句「因为…所以…」；容许啰嗦，不容跨步。
4. **每个抽象结论有手算规模验算**。
5. **⑤ 诚实列「没做」**，并把悬空/未验证项复现一次。
6. **⑥ 只三行**，不复述过程。
7. **承接写在 `depends_on`，不写在行文里**——开头直接讲新命题，不写「接着上一块」。

## 维护

- 范例是**回归资产**：改 `kbcheck.py` 或类型骨架后，`python scripts/kbcheck.py references/examples` 必须 0 错误。
- 新增类型或新形态：先有真实条目跑通，再进骨架表（见 [`skeletons.md`](skeletons.md) 的立项门槛）。
