---
id: net.3.1-N1
statement: TCP 首部的 Data Offset 是 4 bit 字段，以 32-bit 字为单位给出首部长度；合法值 5–15，对应 20–60 字节首部。
formal: Data Offset ∈ [5,15]；首部字节数 = Data Offset × 4
knowledge_type: T2
kind: 规范
strength: S
mastery: 2
depends_on: []
applies_when: 解析或构造 TCP 首部、定位 payload 起点
fails_when: 把 offset 当字节数；忘记选项填充；选项区非 4 字节整数倍
source: RFC 9293 §3.1
---

## 【net.3.1-N1】TCP 首部的 Data Offset 是 4 bit 字段，以 32-bit 字为单位给出首部长度；合法值 5–15，对应 20–60 字节首部。

> **这个知识点是什么：** TCP Data Offset 是 TCP 首部 4 bit 字段，用 32-bit 字表示首部长度，让接收方知道数据从哪里开始。



## ① 定义原文或字段布局

RFC 9293 §3.1：“Data Offset (DOffset): 4 bits. The number of 32-bit words in the TCP Header. This indicates where the data begins. The TCP header (even one including options) is an integer multiple of 32 bits long.”

| 项 | 值 |
|---|---|
| 位宽 / 单位 | 4 bit / 32-bit 字（4 字节） |
| 合法值 / 首部长度 | 5–15 / 20–60 字节（固定 20 + 选项/填充 0–40） |
| 依据 | RFC 9293 §3.1 |

## ② 为什么需要这个定义

> **知识依赖（读之前先核对）：**
>
> | 知识点 | 来源 | 要求 | 一句话描述（可默认成立） | 本处用途 | 假设/场景 | 不成立会怎样 |
> |---|---|---|---|---|---|---|
> | TCP 首部 | 库外 | 只需知道 | 固定 20B 起，Data Offset×4 = 首部长度 | ① 字段定位 | 首部含 options | 偏移算错 |
> | 32-bit 字/字节换算 | 库外 | 只需知道 | 4 B 对齐；offset 以 4 B 为单位 | ② 计算 | 无选项/有选项 | Data Offset 错 |
>
> 以上为本文依赖；不要求先修，但缺哪条结论会失效。

1. TCP 首部变长（选项长度可变），接收端必须知道首部到哪里结束。
2. payload 起点 = 首部起点 + offset×4；没有它只能猜选项长度。
3. 用 4 字节字与 32-bit 对齐单位一致，解析少一次换算；4 bit 刚好覆盖 5–15。

## ③ 备选与对比

| 备选 | 真实代价 |
|---|---|
| 固定 20 字节首部 | 放不下选项，不可行 |
| 8 bit 字节长度 | 多占 2 bit；与 IPv4 IHL 的 4 字节字数惯例不一致 |
| 16 bit 字节长度 | 对最长 60 字节严重浪费，首部变长 |
| 4 bit 字数（采用） | 要记住“乘 4”与“最小 5”，但最省、惯例统一 |

## ④ 边界例

| offset | 首部 | 判 | 为什么 |
|---|---|---|---|
| 5 | 20 B | 合法 | 无选项，等于固定首部 |
| 6 | 24 B | 合法 | 选项+填充共 4 B |
| 15 | 60 B | 合法上限 | 选项 40 B |
| 4 | 16 B | 非法 | 小于固定首部 |
| 非 4 倍 | — | 非法 | 选项必须填充到 4 字节整数倍 |

## ⑤ 使用规则与字段语义

发送端：首部总长 ÷4 写入（5–15），选项填充到 4 字节整数倍。接收端：先校验 5≤offset≤15；payload = 首部起点 + offset×4；选项区 = [20, offset×4)，填充跳过。offset 只描述首部长度，不是 payload 长度。

## ⑥ 回到定义

> **【net.3.1-N1】TCP 首部的 Data Offset 是 4 bit 字段，以 32-bit 字为单位给出首部长度；合法值 5–15，对应 20–60 字节首部。**

- 定义原句：4 bit、32-bit 字、5–15（20–60 B）
- 最易误用：当字节数直接加；忘记填充计入 offset
- 一句话记住：payload 从“首部起点 + offset×4”开始

**自测：**若 MSS 选项 4 B、时间戳 10 B，首部从 20 B 起，Data Offset 应填多少？padding 是几字节？

**答案：**MSS 4 B + 时间戳 10 B = 14 B，补齐到 4 的倍数需 2 B padding，共 16 B；首部 20+16=36 B，Data Offset=36/4=9。