---
id: net.3.2-L1
statement: TCP 用三次握手建立连接：SYN、SYN-ACK、ACK 依次交换并确认双方初始序号，双方进入 ESTABLISHED。
formal: SYN(seq=x) → SYN-ACK(seq=y,ack=x+1) → ACK(seq=x+1,ack=y+1)
knowledge_type: T4
kind: 规范
strength: S
mastery: 2
depends_on: []
applies_when: 理解 TCP 建立连接与失败恢复
fails_when: SYN-ACK 的 ack 写成 x；把最终 ACK 当可有可无
source: RFC 9293 §3.5（连接管理/状态机）
---

## 【net.3.2-L1】TCP 用三次握手建立连接：SYN、SYN-ACK、ACK 依次交换并确认双方初始序号，双方进入 ESTABLISHED。

> **这个知识点是什么：** TCP 三次握手是客户端/服务器交换 SYN/SYN-ACK/ACK、建立双向连接并同步 ISN 的过程。



## ① 场景与角色

客户端主动打开（CLOSED→SYN-SENT）；服务器被动打开（LISTEN→SYN-RECEIVED）。目标：交换并确认双方 ISN、协商选项，双方进入 ESTABLISHED。

## ② 消息与状态

> **知识依赖（读之前先核对）：**
>
> | 知识点 | 来源 | 要求 | 一句话描述（可默认成立） | 本处用途 | 假设/场景 | 不成立会怎样 |
> |---|---|---|---|---|---|---|
> | TCP 报文/状态机 | 库外 | 只需知道 | CLOSED/LISTEN/SYN-SENT/SYN-RECEIVED/ESTABLISHED 迁移（RFC §3.3.2） | ①② 状态 | 正常网络 | 状态判断错 |
> | seq/ack | 库外 | 必须会算 | seq=首字节，ack=下一个期望字节 | ② 消息 | ISN 随机 | ack 写错 |
> | RTO/重传 | 库外 | 只需知道 | 超时重传定时器（指数退避） | ④ 异常 | 正常 RTT | 重传时机错 |
>
> 以上为本文依赖；不要求先修，但缺哪条结论会失效。

| 消息 | 字段 | 状态变化 |
|---|---|---|
| SYN | SYN=1, seq=x | 客户端 → SYN-SENT |
| SYN-ACK | SYN=1, ACK=1, seq=y, ack=x+1 | 服务器 → SYN-RECEIVED；客户端 → ESTABLISHED |
| ACK | ACK=1, seq=x+1, ack=y+1 | 服务器 → ESTABLISHED |

## ③ 正常时序

以 x=1000、y=3000 为例：客户端发 SYN(seq=1000)；服务器回 SYN-ACK(seq=3000, ack=1001)；客户端回 ACK(seq=1001, ack=3001)；双方 ESTABLISHED。

## ④ 异常与失败

| 异常 | 谁触发重传 / 如何恢复 |
|---|---|
| SYN 丢失 | 客户端 RTO 超时 → 重传 SYN（指数退避） |
| SYN-ACK 丢失 | 客户端 RTO 超时重传 SYN；服务器 SYN-RECEIVED 定时器超时 → 重传 SYN-ACK |
| 最终 ACK 丢失 | 服务器 SYN-RECEIVED 定时器超时 → 重传 SYN-ACK；客户端收到重复 SYN-ACK 后再 ACK |

## ⑤ 规范依据

RFC 9293 §3.5（连接管理/状态机）。SYN 占 1 个序号；ack 表示下一个期望字节序号；SYN-RECEIVED 的重传由重传定时器超时或收到重复 SYN 触发。

## ⑥ 设计理由与替代

两次不够：客户端无法确认服务器能发，也无法让服务器确认自己收到了对方 ISN；两次更易被旧重复 SYN 糊弄。四次多余：服务器 SYN 与对客户端 SYN 的 ACK 可合并为 SYN-ACK。

## ⑦ 回到命题

> **【net.3.2-L1】TCP 用三次握手建立连接：SYN、SYN-ACK、ACK 依次交换并确认双方初始序号，双方进入 ESTABLISHED。**

- 成立条件：正常 TCP 连接建立、双方可达
- 最易误用：SYN-ACK 的 ack 写成 x（忘 SYN 占序号）
- 一句话记住：SYN-ACK 是“我的 SYN + 对你的 ACK”二合一

**自测：**若 SYN-ACK 丢失，画出双方状态并标出谁在何时重传；再说明最终 ACK 丢失时为什么是服务器重传。

**答案：**SYN-ACK 丢失时，客户端在 SYN-SENT 等 RTO 重传 SYN；服务器在 SYN-RECEIVED 定时器超时重传 SYN-ACK。最终 ACK 丢失时，服务器仍停在 SYN-RECEIVED，由它重传 SYN-ACK。