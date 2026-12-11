---
id: net.3.2-L1
statement: TCP 用三次握手建立连接：客户端发送 SYN、服务器回 SYN-ACK、客户端再回 ACK，双方各确认对方的初始序号后进入 ESTABLISHED。
formal: SYN(seq=x) → SYN-ACK(seq=y,ack=x+1) → ACK(seq=x+1,ack=y+1)
knowledge_type: T4
topic: 计算机网络/TCP 连接管理
kind: 规范
strength: S
mastery: 2
depends_on: []
applies_when: TCP 建立连接；理解三次握手与失败恢复
fails_when: SYN-ACK 的 ack 写成 x；把最终 ACK 当可有可无
source: RFC 9293 §3.5（连接管理/状态机）
---

## 【net.3.2-L1】TCP 用三次握手建立连接：客户端发送 SYN、服务器回 SYN-ACK、客户端再回 ACK，双方各确认对方的初始序号后进入 ESTABLISHED。

> **这个知识点是什么：** TCP 三次握手是客户端/服务器交换 SYN/SYN-ACK/ACK、建立双向连接并同步 ISN 的过程。

> **知识依赖（读之前先核对）：**
>
> | 知识点 | 来源 | 要求 | 一句话描述（可默认成立） | 本处用途 | 假设/场景 | 不成立会怎样 |
> |---|---|---|---|---|---|---|
> | 库内前置 | 库内 | 只需知道 | 本库暂无已入库前置；本文不依赖库内条目 | — | — | 不适用 |
> | TCP 状态机 | 库外 | 只需知道 | 连接在 CLOSED/LISTEN/SYN-SENT/SYN-RECEIVED/ESTABLISHED 间迁移（RFC §3.3.2） | ④ 异常、⑥ 理由 | 正常网络、无中间盒改写 | 状态判断错 |
> | TCP 首部 seq/ack/窗口 | 库外 | 必须会算 | seq=本段首字节，ack=下一个期望字节；窗口 [rcv_nxt, rcv_nxt+window) | ④ 判定 | 首部 20B 起、选项按 offset 计 | 重传/判定错 |
> | RTO/重传 | 库外 | 只需知道 | 超时定时器触发重传（指数退避） | ④ 异常 | 正常 RTT、无拥塞 | 谁重传/何时重传错 |
> | 四元组 | 库外 | 只需知道 | 源/目的 IP:port 四元组唯一标识连接 | ④ 重复 SYN | 连接未复用 | 旧/新连接混淆 |
>
> 以上为本文依赖；不要求先修，但缺哪条结论会失效。

## ① 场景与角色

**角色**：客户端（主动打开，active open）发起连接；服务器（被动打开，passive open）在 LISTEN 状态等待。

**目标**：双方交换并确认各自的初始序号（ISN, Initial Sequence Number），确认双向可达，协商 MSS/窗口缩放/SACK 等选项，最后双方都进入 ESTABLISHED。

> 学习者会追问：为什么服务器必须先 LISTEN？——握手不是"客户端单方面建立"，服务器要有一个等待 SYN 的端点；没有 LISTEN 的端点收到 SYN 会回 RST。

## ② 消息与状态

**三条消息（字段为最小集；选项略）：**

| 消息 | 关键字段 | 方向 | 作用 |
|---|---|---|---|
| SYN | `SYN=1, seq=x` | 客户端 → 服务器 | 宣告客户端 ISN=x，请求建立 |
| SYN-ACK | `SYN=1, ACK=1, seq=y, ack=x+1` | 服务器 → 客户端 | 宣告服务器 ISN=y，并确认收到 x（下一个期望 x+1） |
| ACK | `ACK=1, seq=x+1, ack=y+1` | 客户端 → 服务器 | 确认收到 y（下一个期望 y+1），连接建立 |

**状态表（RFC 名称；拼写以 RFC 9293 为准，待核对）：**

| 时刻 | 客户端状态 | 服务器状态 |
|---|---|---|
| 初始 | CLOSED | LISTEN |
| 发送 SYN 后 | **SYN-SENT** | LISTEN |
| 服务器收到 SYN、发 SYN-ACK 后 | SYN-SENT | **SYN-RECEIVED** |
| 客户端收到 SYN-ACK、发 ACK 后 | **ESTABLISHED** | SYN-RECEIVED |
| 服务器收到最终 ACK 后 | ESTABLISHED | **ESTABLISHED** |

> 学习者会追问：客户端发完最终 ACK 就 ESTABLISHED，但此时服务器可能还没收到 ACK——这算不算"半开"？——客户端认为已建立、服务器仍在 SYN-RECEIVED；最终 ACK 丢失时靠服务器重传 SYN-ACK 收敛（见 ④）。

## ③ 正常时序

以客户端 ISN \(x=1000\)、服务器 ISN \(y=3000\) 为例：

```text
客户端                                    服务器
CLOSED                                    LISTEN
  |  SYN  seq=1000                            |
  |------------------------------------------>|  收到 SYN：记录 ack 期望 1001
SYN-SENT                                    SYN-RECEIVED
  |  SYN-ACK  seq=3000  ack=1001              |
  |<------------------------------------------|
  |  收到 SYN-ACK：记录 ack 期望 3001          |
  |  ACK  seq=1001  ack=3001                  |
  |------------------------------------------>|  校验 ack=3001
ESTABLISHED                                 ESTABLISHED
  |  数据（可携带 ACK，seq 从 1001 继续）       |
```

**为什么 seq 各 +1**：SYN 本身占一个序号（SYN 会消耗一个序列号），所以确认号是 `对方的 ISN + 1`；最终 ACK 的 `seq=x+1` 是客户端第一个数据字节的序号（若首个数据段跟在 ACK 上，也从这个序号起）。

**接收窗口判定**：窗口 \([rcv\_nxt, rcv\_nxt+window)\)，**检查 seq 本身**是否在窗口内；`ack=1001` 只表示“已确认到 1000、下一个期望 1001”，不是 `seq=1001`。例：\(rcv\_nxt=1001\)、window=1000，SYN(seq=1001) 在窗口内；SYN(seq=5000) 不在窗口内。

> 学习者会追问：SYN 为什么要占一个序号？——否则 SYN 的确认与第一个数据字节的确认无法区分；"SYN 占 1 个序号"是 TCP 序号空间的规定。

## ④ 异常与失败

| 异常 | 发生什么 | 如何收敛 / 风险 |
|---|---|---|
| SYN 丢失 | 服务器无感知；客户端在 SYN-SENT 等 SYN-ACK，**重传定时器（RTO）超时 → 重传 SYN**（指数退避） | 重传成功则继续；多次失败由上层超时/放弃 |
| SYN-ACK 丢失 | 客户端 RTO 超时 → 重传 SYN；服务器在 SYN-RECEIVED 未收到最终 ACK，**重传定时器超时 → 重传 SYN-ACK** | 双方各自重传，靠 seq/ack 匹配收敛 |
| 最终 ACK 丢失 | 服务器在 SYN-RECEIVED 等 ACK，**重传定时器超时 → 重传 SYN-ACK**；客户端收到重复 SYN-ACK 后再发 ACK | 客户端已 ESTABLISHED，可能先发数据；服务器收到重复 ACK/数据后转 ESTABLISHED |
| 双方同时打开（同时发 SYN） | 各自进入 SYN-SENT，收到对方 SYN 后转 SYN-RECEIVED，最终可建立（同时打开） | 协议允许；不是常规路径 |
| 旧重复 SYN 到达 | 服务器若在 SYN-RECEIVED 收到重复 SYN，会**重发 SYN-ACK**（重传由重复 SYN 或定时器触发）；可能形成半开 | 三次握手 + ISN 随机化降低旧连接干扰；残留半开由 RST/超时清理 |
| SYN 洪泛（半开攻击） | 服务器耗尽 SYN-RECEIVED 资源 | 用 SYN cookie 等机制缓解（实现/规范扩展，待核对） |

> 学习者会追问：最终 ACK 丢失时，客户端已经开始发数据，服务器还在 SYN-RECEIVED，数据会怎样？——服务器按 SYN-RECEIVED 处理，通常先忽略/缓存异常段并重传 SYN-ACK；客户端重发 ACK 后恢复。具体行为依实现，不在规范强制范围内。

## ⑤ 规范依据

- **状态机**：RFC 9293 §3.3.2（TCP Connection States）规定 CLOSED / LISTEN / SYN-SENT / SYN-RECEIVED / ESTABLISHED 等状态及转移；本节状态名与转移按此条款。
- **建立连接**：RFC 9293 §3.5（Connection Establishment）规定三次握手、SYN 占一个序号、确认号为"下一个期望的字节序号"、建立后双方进入 ESTABLISHED。
- **SYN-RECEIVED 的重传**：由**重传定时器超时**或**收到重复 SYN** 触发；退避/重试次数属实现细节，不在 §3.5 的强制条款内。
- RFC 793（1981）为历史版本；三次握手的核心机制未变。

> 学习者会追问：为什么最终 ACK 丢了是服务器重传，而不是客户端重传？——客户端发完 ACK 已进 ESTABLISHED，重传责任落在仍停在 SYN-RECEIVED 的服务器（定时器/重复 SYN 触发）。

## ⑥ 设计理由与替代

**为什么是三次，不是两次？**

1. **两次不够**：两次只能让客户端知道服务器收到了 SYN、服务器知道客户端能发；服务器无法确认客户端收到了 SYN-ACK（即无法确认客户端已知自己的 ISN）。
2. **旧重复 SYN 风险**：两次时一个迟到的旧 SYN 可能让服务器单方面进入 SYN-RECEIVED；第三次 ACK 让客户端能对不匹配的 SYN-ACK 回 RST，减少半开。
3. **四次多余**：服务器的 SYN 与对客户端 SYN 的 ACK 可合并为一条 SYN-ACK，合并后正好三次。

**替代/演进**：TCP Fast Open 允许在 SYN 中携带数据以减少 RTT（规范扩展，本条不展开）；QUIC 用 0-RTT/1-RTT 建连（另一协议，本条不展开）。这些不改变"经典 TCP 三次握手"的机制描述。

> 学习者会追问：三次握手能防住所有旧连接吗？——不能完全防住；它降低风险，配合 ISN 随机化、RST、超时清理，不能当成"绝对安全"。

## ⑦ 回到命题

TCP 用三次握手建立连接：客户端发送 SYN、服务器回 SYN-ACK、客户端再回 ACK，双方各确认对方的初始序号后进入 ESTABLISHED。
最易误用的点：把 SYN-ACK 的 `ack=x+1` 写成 `ack=x`（忘了 SYN 占一个序号），或把最终 ACK 当成"可有可无"。
一句话记住：**三次 = 两个方向各一次"我收到你的 ISN"，SYN-ACK 把服务器的 SYN 和 ACK 合并成一步。**

**自测：**若 SYN-ACK 丢失，画出双方状态并标出谁在何时重传；再说明最终 ACK 丢失时为什么是服务器重传。

**答案：**SYN-ACK 丢失时，客户端在 SYN-SENT 等 RTO 重传 SYN；服务器在 SYN-RECEIVED 定时器超时重传 SYN-ACK。最终 ACK 丢失时，服务器仍停在 SYN-RECEIVED，由它重传 SYN-ACK。
