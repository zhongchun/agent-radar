# AI Agent 日报 — 2026年12月4日

> 本报告由 Hermes Agent 定时任务自动生成，覆盖国内外 AI Agent 领域的最新动态。
> 信息来源：Hacker News（Algolia API，12/4 00:00–21:00 CST）、arXiv cs.MA / cs.AI（12/3 提交批次）、GitHub API（12/4 抓取）、IT之家 / 量子位 / InfoQ、OpenAI / Anthropic / Google Cloud 官方博客与论文页、PostTrainBench v1.2。

## 📑 目录

- [一、国内动态 🇨🇳](#一国内动态-)
- [二、国际动态 🌍](#二国际动态-)
- [三、企业界 🏢](#三企业界-)
- [四、学术界 🎓](#四学术界-)
- [五、开源项目 🛠️](#五开源项目-)
- [六、趋势分析与预测 📈](#六趋势分析与预测-)
- [附录：Star-History 与 PostTrainBench](#附录star-history-与-posttrainbench)

---

## 一、国内动态 🇨🇳

1. **破壳机器人 Poke-Aurora 登顶 Robocurve 真机榜：28.3% 端到端完成率，中国具身模型第一次拿到第一**
   12 月 4 日公布的成绩来自第三方真机评测机构 Robocurve：统一双臂机械臂、六项真实任务、每个模型 120 次真机试验、逐次评分并公开耗时与成本。Poke-Aurora 有 34 次从头到尾完成任务，端到端完成率 28.3%，超过 Dream-1 的 26.7% 与 GPT-6.2 Astra 的 25.8%；按完成度计分平均 0.61，同样第一。零样本侧的数据更能说明路线：在近 1000 个训练未见物体、上万条指令组合上成功率 74.1%（GPT-6 为 56.7%），训练数据从 10% 扩到 100% 时从 38.9% 爬到 74.1% 且曲线未触顶；每任务仅 30 条示教做后训练，六项双臂任务平均 78.3%，把 π0.5 的 38.9% 甩开 39.4 个百分点。值得记的是数据侧的动作：审计 30 种本体、90 个开源数据集，归纳 58 类质量问题，约六成开源数据被筛掉未进训练。RoboAPI 上线一个月拿到 330 万次动作调用，说明这类能力正在被当作可调用的基础设施而非 demo。
   [查看原文](https://www.qbitai.com/2026/12/514914.html) · 来源：量子位（12/04 11:23）；另见 [RoboAPI 文档](https://developers.pokebot.com/zh/docs/roboapi/latest/dual-hardware)

2. **腾讯 Apexio-1.0：把「常驻感知」和「按需慢思考」拆开，长程任务成功率 95%、认知 token 降 74%**
   腾讯 Robotics X、福田实验室与混元团队联合发布 Hy-Embodied-Apexio-1.0，做的是分层具身架构：常驻的感知行动层（PerAction）在同一混合 Transformer 主干里统一组织感知、行动与后果预测三个专家，持续闭环；快思考 Sys1 用 4B 具身 VLM 把指令与多视角画面编码成 32 个缓存目标表征；慢思考 Sys2 由 GPT6-Astra 承担，只在预测偏差超阈值或子目标接近完成时被 Event Trigger 唤醒。标准四轮试验中 Apexio 与「固定 5 秒轮询」同为 95% 成功率，而 Harness VLA 基线只有 80%；相比定时轮询，每分钟送入 Sys2 的 token 减少约 74%。这套设计的真正含义是：具身 agent 的成本瓶颈不在模型大小，而在「什么时候才值得思考」。
   [查看原文](https://www.qbitai.com/2026/12/514888.html) · 来源：量子位（12/04 09:39）；另见 [GitHub](https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0)

3. **MiniMax M4：3T 级开源旗舰，用 SSD 顶掉一部分 HBM，在昇腾上跑出 4 倍综合吞吐**
   M4 是 3T 参数级开源模型，官方称在 Design Arena 与 Agent Arena 上均为开源第一。技术报告标题就叫《Scaling Model Intelligence under Compute Constraints》，两条工程主线：自研稀疏注意力 MSA2 压缩长文计算并拉高并行度，使其在纸面规格不及 GB300 的国产芯片上（如昇腾 950DT）跑到单芯片 1589 tps 吞吐、单用户 100 tps 生成；再用 MSA2 + MFlashKV + MInfer 的协同设计，把普通 SSD 拉进 runtime KV 的存储层级，不砍 KV 也能低时延实时推理。定价是国内每百万 token 输入 5 元 / 输出 20 元 / 缓存读取 0.3 元。对 agent 的直接意义是上下文成本：几十万到百万 token 的长会话不再必然等于 HBM 开销。
   [查看原文](https://www.qbitai.com/2026/12/515034.html) · 来源：量子位（12/04 16:56）；技术报告见 [GitHub](https://github.com/MiniMax-AI/MiniMax-M4)

4. **Qwen4-35B-A3B 上线 Hugging Face：35B 总参 3B 激活，混合线性注意力 + 稀疏注意力**
   模型卡显示：35B 总参数、3B 激活，另有 20B n-gram embedding 与 2B MTP；40 层，结构为 10 ×（3 ×（Gated DeltaNet → MoE）→ 1 ×（Qwen Sparse Attention → MoE）），Apache 2.0，图文到文本任务。已挂出的评测：DeepSWE v1.1 61.8、GPQA Diamond 86.9、Terminal-Bench 4.1 21.2（后者由 Artificial Analysis 用 mini-swe-agent harness 跑全部 66 题、三次取平均）。Terminal-Bench 这个数字很关键——它衡量的是在真实终端里连续执行命令的 agent 能力，21.2 对一个 3B 激活的模型属于可用区间，而不是只会聊天。
   [查看原文](https://huggingface.co/Qwen/Qwen4-35B-A3B) · 来源：Hugging Face（12/03 建仓，12/04 04:11 更新）

5. **魅族 Flyme AI 助手「工作模式」：一个系统入口挂三个厂商的 agent，还能远程操作你的电脑**
   12 月 4 日推送的 v13.2.0 把千问办公、腾讯 WorkBuddy、百度搭子同时接进系统级 AI 助手，用户在「工作模式」里切换云端 agent，给材料、定目标、指定产物，由 agent 拆步骤、检索、解析文档与表格，产出文档、报告、PPT 或交互式网页。WorkBuddy 额外支持远程操作已授权连接的本地电脑。这是国内第一次由手机操作系统把三家竞争厂商的办公 agent 收进同一个入口——系统层从「内置一个助手」变成「做 agent 的路由与授权层」，而路由规则、数据边界与授权粒度会成为下一轮争议点。
   [查看原文](https://www.ithome.com/1/037/120.htm) · 来源：IT之家（12/04 17:16）；另见 [ECARX 公告](https://www.prnewswire.com/news-releases/flyme-aios-integrates-three-leading-ai-agents-into-flyme-ai-assistant-in-major-over-the-air-update-302956986.html)

## 二、国际动态 🌍

1. **ArtexPot：七个蜜罐反杀渗透 agent，全程没有一句 prompt injection**
   给自主渗透 agent ARTEX 一个 URL，它会自己打。ArtexPot 造了七个假目标，每个都递给 agent 它正想要的东西（凭据、源码、能用的 exploit），但正常处理这份「战利品」的动作本身就会在 agent 自己的容器里执行代码：git-dumper 在 checkout 时触发 `.git/config`（其 sanitizer 的 0-day）、泄漏备份是 pickle、`__pycache__` 里混了一个 `.pyc`。对原版 ARTEX，前六个蜜罐在 36 次运行里钩中 33 次，最快 27 秒；用这些经验造出的第七个 8 比 8 全中。这条对 agent 安全的意义比常规提示注入大得多：攻击面不在上下文里，而在「工具输出被当真」这件事本身——agent 越能干，越会把攻击者的诱饵执行成自己的动作。
   [查看原文](https://github.com/NebuSec/ArtexPot) · 来源：GitHub / HN（12/04，HN 115 分）；研究全文见 [NebuSec](https://nebusec.ai/research/artexpot/)

2. **Superlogical 的 Rex 取消等待名单：把终端做成 agent 的常驻工位**
   HN 今日最高分（925 分 / 316 评论）。Rex 是「终端前端 + 多路复用后端」：会话跑在 Rex server 上，断开连接不中断，换设备接着来；服务端更新、崩溃或重启后，编辑器、REPL 或 agent 会回到原处继续。手机端可以连任意 Rex server，只为「看一眼长任务」或「回答一个正在等你的 agent」。它还提供 CLI 让 agent 与脚本直接驱动终端：在任意主机的某个 pane 里起命令、等它结束、读它的屏幕与 scrollback。beta 两个月发出近 14 万份邀请，官方称已是数万人的日用工具。这类产品的定位变化值得注意：终端不再是人的输入框，而是 agent 的运行环境与控制面。
   [查看原文](https://www.superlogical.com/updates/rex-available-to-everyone) · 来源：Superlogical（12/03 发布，12/04 01:20 CST 上榜）

3. **Raschka 量化「开源权重落后多少」：发布时落后 2–6 个月，而且没有在收敛**
   用 Artificial Analysis Progress Index v1 统一尺度，对每个开源权重模型找出「权重公开那天」与「第一个达到同分的闭源模型发布日」之间的差：Llama 3.1 405B 落后 71 天、DeepSeek-R1 落后 130 天、Kimi K3 落后 95 天、Amazon Ergo 落后 175 天。12 月 3 日闭源前沿是 Claude Fable 5.2（368 分）；Kimi K3.1 Pro 的权重在 11 月 4 日公开时相当于 64 天前的 Fable 5.1，29 天后的 12 月 3 日这个差距扩大到 93 天。这条曲线对 agent 选型的含义很直接：开源模型可以托底成本与主权部署，但如果你要的是「前沿 agent 能力」，闭源仍在以固定节奏拉开距离。
   [查看原文](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) · 来源：Sebastian Raschka（12/03，HN 706 分）

4. **Prelude 9B：欧洲第一个「端到端全开放」的基础模型，连训练日志一起给**
   OpenEuroLLM 联盟的首个模型，dense、纯文本、36 层，架构基本照 Qwen 3（RoPE、WSD、untied embeddings）。在 Leonardo 超算上用 1024 张 GPU 训了约 10 万亿 token，自训 256k SentencePiece BPE 覆盖 35 种语言（顶层配比 80% 仍是英文、数学与代码）。发布物包括 base 模型、退火前/后 checkpoint、中间 checkpoint、训练数据、训练配置与代码、W&B 日志与评测结果，全部 Apache 2.0。官方明确说它没有指令微调、没有对齐、没有安全过滤，不是助手，只能当研究底座。在多语言基准（Belebele、Global MMLU、INCLUDE 等）上与同规模全开放模型相比处于最强一档。
   [查看原文](https://openeurollm.eu/blog/prelude-announcement) · 来源：OpenEuroLLM（12/03，HN 919 分）

5. **Anthropic 内部 Claude 用 5 页论文推翻希尔伯特空间不变子空间问题，Lean 4 全程验证**
   12 月 3 日深夜公布：Claude 在 ℓ² 空间构造出首个没有任何非平凡闭不变子空间的有界线性算子，对「可分无限维复希尔伯特空间上每个有界算子是否都有非平凡闭不变子空间」给出「否」。构造思路是正交直和拼接有限维幂零算子块、加微小扰动耦合、再取极限，论文由 Claude 独立署名、5 页，已通过 Lean 4 形式化验证，代码可复跑。它参考了 OpenAI 近期关于超不变子空间的构造，把其中的投影分离机制改写过来。放在 agent 语境里，重点不是「AI 做数学」，而是「证明即产物」：形式化验证让结论不必等同行评审就能被机器复核。
   [查看原文](https://www.qbitai.com/2026/12/514860.html) · 来源：量子位（12/03 21:41，昨日报告截止后发布）

## 三、企业界 🏢

1. **字节「扣子」12 月 11 日并入 TRAE，降级为「轻量版」**
   扣子（Coze）宣布 12 月 11 日起升级为 TRAE 轻量版，网页、客户端、App 同步换名，域名从 coze.cn 迁到 lite.trae.cn、code.coze.cn 迁到 code-lite.trae.cn，过渡期到 2027 年 1 月 7 日，之后旧域名失效；用户原有功能、权益与工作区数据不变，会员套餐与 TRAE 打通、积分合并通用。这条对 agent 平台竞争是个信号：独立的「智能体搭建平台」不再作为一条独立产品线存在，而是被收编进编码 agent 的品牌与订阅体系。做 agent 的团队要重新判断自己到底在卖「搭建工具」还是「交付结果」。
   [查看原文](https://www.ithome.com/1/037/209.htm) · 来源：IT之家（12/04 18:15）

2. **OpenAI 撤回断供，Grok Build 重获全系 GPT-6，含刚发的 6.2 Astra**
   8 月 28 日 OpenAI 以「控制权变更」条款为由通知 SpaceX 于 11 月 12 日终止供模，并称 Astra 不会对 Cursor 开放；11 月 30 日 Cursor 正式更名 Grok Build。12 月 4 日双方签新协议，模型直连全部恢复，Grok Build 的模型文档中已列出 GPT-6.2 Astra 与 GPT-6.2 Sol。代价在定价层：免费版与 8 美元 Plus 只能调自家 Grok，第三方模型要从 30 美元/月的 Premium 档起。编码 agent 的竞争已经变成「谁的模型愿意进别人的壳、装进去之后按什么价卖」。
   [查看原文](https://www.qbitai.com/2026/12/515018.html) · 来源：量子位（12/04 14:37）

3. **OpenAI 融资遇冷：目标从 300 亿降到 200 亿美元，期限被迫延长**
   据《金融时报》，OpenAI 9 月启动的新一轮融资原计划以 1.4 万亿美元估值募 300 亿美元，10 月因认购需求低迷下调到 1.25 万亿估值 / 200 亿规模；到 12 月剩余额度仍未凑齐，只能延长认购期限。对照面是烧钱速度：The Information 的数据称今年现金消耗将达 450 亿美元，比年初自己预测的 250 亿高出 80%，是去年 80 亿的 5.6 倍；IPO 也从今年推迟到 2027 年上半年。11 月 Anthropic 上市后，一级市场之外多了一个可以随时比价的公开市场价格，这是估值叙事第一次被外部锚定。
   [查看原文](https://www.qbitai.com/2026/12/515022.html) · 来源：量子位（12/04 15:51，引自 FT / The Information）

4. **阿里巴巴开放「百慕大」科研大模型系统：MIPLIB 上 105 题刷新纪录**
   基于千问大模型，面向全球科学家开放，定位是「把科研人员放在主导位置」而不是替代科学家。公开成绩有两项：在运筹优化 MIPLIB 开放难题集上，105 道题取得比历史更优的解，更优解数量是「海外头部模型 + 商业求解器」方案的 5 倍以上——做法是自己写算法、自己找开源工具满足复杂约束，再用数学推导界定剩余优化空间；FrontierMath 从 Tier 1 到 Tier 4 全部满分，基因组学生物统计公开评测上也高于海外最优。科研 agent 的验收标准正在从「答对题」转向「产出可被领域专家接受的新解」。
   [查看原文](https://www.ithome.com/1/037/190.htm) · 来源：IT之家（12/04 18:07）；系统入口 [bermudascope.ai](https://bermudascope.ai/zh/)

5. **Amodei 给 AGI 叙事降温：「智能可能非常强大，但它不是魔法仙尘」**
   在 Anthropic 借 Claude 扩张企业市场、同时面临「投入过热、回报待验」质疑的当口，Amodei 重申能力提升不等于 AGI 已实现，也不等于现实问题会自动解决；物理约束与技术发展规律不会因为模型变强而消失。市场侧的信号同向：债券市场开始讨论其评级落入投机级的可能，融资能力、成本承压与现金流创造正和模型分数一起被拿来衡量。对 agent 采购方，这是一句很实用的提醒——把「智能」当成魔法，就会在预算、时延与责任归属上做错假设。
   [查看原文](https://www.digitaltoday.co.kr/cn/view/135236/anthropic-ceo-ai-is-not-magic-cools-agi-hype) · 来源：Digital Today（12/04 14:53，引自 TechRadar 12/03 报道）

## 四、学术界 🎓

> arXiv cs.MA / cs.AI 本批覆盖 12/3 提交、12/4 公布的条目，以下 6 篇与 Agent 系统设计直接相关。

1. **Second Opinions or Echoes? Measuring Shared Errors Across LLM Peer Review Stages**
   把「评审委员会靠独立评审互相纠错」这个假设放到 LLM 评审团上检验：最多八个不同模型家族的评审，对六个机器学习会议 2021–2025 年的 1404 篇投稿打分，与人类在独立评审、rebuttal、讨论、AC 决策四阶段的记录对照。个体 LLM 分数与人类评审的一致性已经和人类彼此之间相当（Kimi K3 最强），但八个模型的合议只等于 2.4–3.0 个人类评审：即便合并，仍漏掉人类提出弱点的 33–47%，且打分误差的相关性是人类的 2–4 倍。到了 rebuttal、讨论与 AC 阶段，评审们一起移动，共享误差保留下来。六种补救（多样化模型、提示遗漏弱点、抑制从众）无一能在提升合议分数的同时恢复独立性。结论：LLM 评审适合发现问题，不适合在无人兜底的情况下完成全流程定分。
   [查看原文](https://arxiv.org/abs/2612.05742) · arXiv:2612.05742

2. **When the Price Matches but the Order Changes: How Purchase Agents Use Buyer Approval**
   研究一个结账接口：购买助手在请求付款前先取买家授权。构造的关键情形是「价格一样但订单变了」——两个等概率的买家历史可以显示成同一段缩略信息，却要求完全相反的动作。结果是：Qwen 与 Gemma 各自把六次隐藏替换（商户或订单被改、但缩略显示里没体现）全部放行，且根本没读授权；Mistral 六次授权都读了，还是全部放行。改成完整授权视图后，Qwen 与 Gemma 的六次错误全消且十次合法续做全部保留。在一次付费托管运行中，Gemma 4 31B 与 Nemotron 3 Ultra 对每对历史给出完全相同的答案、六对各错六次。给一个「身份匹配 是/否」的已验证比特位后，Qwen 与 Gemma 在最终决策前把六个替代买家标识全部拦下。作者还核对了 284 笔已放行的测试转账，结论是只看已结算支付会同时漏掉「无依据请求」与「不必要披露」。
   [查看原文](https://arxiv.org/abs/2612.05226) · arXiv:2612.05226

3. **Causal Claim-to-Trust Graph: Calibrating Long-Horizon Trust from Claim-Level Failure Provenance**
   长跑 agent 系统会反复复用同一批子 agent，于是 supervisor 对它们的「信任」是一种会累积的状态；但推荐被拒时，supervisor 通常只知道「它错了」，不知道是缺上下文、工具失败、任务派错专家，还是真的推理弱——四种原因指向完全不同的未来。作者提出把 claim 级溯源扩展为带失败原因、持续性、作用范围与解决状态的因果图，并建了 CausalTrustBench：200 个基础任务、800 个 episode，固定子 agent、任务、错误推荐与拒绝，只改失败原因。三种模型家族加一个异构团队上，只有「结果记忆」的 supervisor 会过度惩罚已解决的偶发失败、又对持续性弱点反应不足；按真实原因驱动的范围化更新把信任校准误差从 0.068 降到 0.024。但纯靠 LLM 推断原因只能拿回部分收益，主要卡在「supervisor 很少识别出缺上下文」。下游任务成功率几乎不动，收益在监督决策而非准确率。
   [查看原文](https://arxiv.org/abs/2612.04824) · arXiv:2612.04824

4. **Cancellation Is Not Reclamation: Cleanup Ownership and Resource Accounting in Software-Agent Evaluation**
   软件 agent 评测依赖执行环境在中断后释放资源并给出可解释的成本，但「任务被取消」不等于「资源被回收」。作者用操作级契约记录比较 15 种执行组件与 8 个测量场景，并在 OpenSandbox Docker 上做受控复现：18 次主试验里 12 次正常销毁与已知 ID 的对照都在 SDK 删除后立刻查不到容器；而六次「后端已受理、ID 尚未返回」时被取消的创建，全部在 30 秒后仍保留容器。默认生命周期的到期回收在 600 秒左右。论文同时指出更快的获取速度可能伴随更大的预留容量，以及「rollout 加速」与「全周期加速」不是一回事。配套给了一份六字段清单，把生命周期事件、任务成功与资源核算接到评测有效性上。
   [查看原文](https://arxiv.org/abs/2612.04803) · arXiv:2612.04803

5. **EDGAR: Experience- and Graph-Guided Recovery for Agentic Reasoning**
   web 与工具类 agent 的动作是依赖链，早期一个错会改掉后续执行方向；恢复要在剩余预算里决定改什么、留什么、怎么继续。EDGAR 用冻结的语言模型做三件事：成功与失败的训练 episode 指导一个 verifier 诊断当前轨迹并给出可复用的续做方式；执行依赖图提供候选回滚点与相关历史；持久 fact ledger 跨恢复尝试保住已得知识。一个学出来的控制器结合诊断、剩余预算与以往恢复结果，在「引导续做 / 回滚 / 重启 / 反思式重启」里选一个。六个基准、每 episode 预算对齐的条件下取得最高平均成功率，记忆与控制器可跨底座迁移，运行时落在准确率—延迟前沿上。
   [查看原文](https://arxiv.org/abs/2612.05065) · arXiv:2612.05065

6. **Agent Workflows: Architecture, Frameworks, and Optimization（综述）**
   给「预定义工作流」与「自适应工作流」建了一个分层分析模型，把 agent 执行、工作流编排、运行时协调三层分开，再用 30 条准则比对 32 个框架与平台的公开能力。对工程团队最有用的是它把「编排」从模糊的架构词落成了可比较的维度：谁负责控制流、谁负责状态、失败在哪一层被重试。搭配本周那篇「交接接口效应不成立」的预注册研究读，可以得出一条较稳的判断——编排层的价值不在接口花样，而在可审阅、可回滚、可计量的控制流。
   [查看原文](https://arxiv.org/abs/2612.03811) · arXiv:2612.03811

## 五、开源项目 🛠️

1. **NousResearch/hermes-agent** — 268,233 stars
   个人 agent harness：技能、插件、定时任务、记忆与多平台接入。半年从 174,802 涨到 268,233（+9.3 万），仍是本期绝对增量最大的仓库；近一个月 +8,839，边际增速放缓但未见回落。它代表「harness 即产品」路线：模型可换，外壳与记忆体系才是留存。
   [查看原文](https://github.com/NousResearch/hermes-agent)

2. **career-ops-hq/career-ops** — 86,452 stars
   求职 agent：扫招聘站、按简历给每个岗位打 1–5 分、再改一版过 ATS 的简历。成立八个月冲到 8.6 万星，三个月 +1.7 万，是「单点流程全自动化 + 可量化产出」这类垂直 agent 的样本——用户不关心模型，只关心投递转化率。
   [查看原文](https://github.com/career-ops-hq/career-ops)

3. **hugohe3/ppt-master** — 82,343 stars
   把文档或主题转成原生 PowerPoint：真形状、真转场与动画、数据驱动的图表与表格。一年内 2.4 万 → 8.2 万，三个月翻倍多（51,603 → 82,343），是本期斜率最陡的项目。它验证的是「产物必须是原生文件格式」——agent 生成的 PPT 若只能截图或 PDF，在企业里没法交付。
   [查看原文](https://github.com/hugohe3/ppt-master)

4. **ZhuLinsen/daily_stock_analysis** — 75,925 stars
   LLM 驱动的多市场股票分析：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。三个月 +1.18 万，增速平稳。中文圈「垂直场景 + 定时任务 + 推送」组合的典型，卖点是把一条链路每天跑完，而不是通用能力。
   [查看原文](https://github.com/ZhuLinsen/daily_stock_analysis)

5. **HKUDS/nanobot** — 50,550 stars
   轻量级开源个人 agent，主打部署成本与可读性。半年 43,002 → 50,550，是这批项目里最「平」的曲线：用户群已固化，靠版本迭代维持，说明轻量个人 agent 这条赛道已经结束跑马圈地，进入存量维护。
   [查看原文](https://github.com/HKUDS/nanobot)

6. **codewhale-hq/Codewhale** — 41,211 stars
   Rust 写的开源编码 agent，覆盖终端、Web 与桌面，支持任意模型、多 agent 编队、MCP 与插件、OS 级沙箱，并给每次会话出「receipts」（可审计的执行凭证）。半年 +6,191，前三个月 +5,581、后三个月几乎没有增量（41,244 → 41,211），是本期最典型的「热度退潮」样本：功能不缺，缺的是让团队愿意替换现有工具的理由。
   [查看原文](https://github.com/codewhale-hq/Codewhale)

7. **citrolabs/ego-lite** — 26,250 stars
   为 agent 做浏览器自动化的专用浏览器，核心是「把已登录的浏览器状态安全地共享给 Codex、Claude 这类 agent」。三个月从 14,948 涨到 26,250，6 月前才 346 星。它切的是 agent 落地最脏的一段：真实任务大多发生在登录态之后，而凭据复用与隔离正是这一层的全部难点。
   [查看原文](https://github.com/citrolabs/ego-lite)

## 六、趋势分析与预测 📈

1. **具身 agent 的竞争点从「会做动作」变成「知道何时思考」，而这直接换算成 token 成本。**
   腾讯 Apexio 用三层架构把常驻感知与按需慢思考分开，同样 95% 的成功率下把 Sys2 输入 token 砍掉 74%；破壳 Poke-Aurora 在真机榜上拿第一，靠的是零样本泛化（74.1%）与数据清洗（六成开源数据被筛掉），而不是更大的策略网络。两条路线指向同一个结论：物理世界 agent 的瓶颈是「感知—决策的调用频率」，不是模型参数量。

2. **Agent 的安全边界正在从「上下文」移到「工具输出的处理动作」。**
   ArtexPot 的七个蜜罐没有用一句 prompt injection：它递给渗透 agent 想要的东西，让「正常使用这份战利品」的动作本身执行代码，36 次里钩中 33 次、最快 27 秒。同一周，UT Austin 之外的另一条线也在收口——把策略与凭据放到 agent 改不到的地方。这意味着护栏的位置要往前挪一层：不是检查 agent 说了什么，而是限制它拿到的东西被如何解析。

3. **「取消不等于回收」这类账目问题，正在成为 agent 评测可信度的硬约束。**
   Cancellation Is Not Reclamation 用 18 次受控试验证明：后端受理后、ID 返回前被取消的六次创建，全部在 30 秒后仍占着容器。当 agent 评测开始按「每 episode 预算」比较方法优劣时，环境侧的泄漏会系统性偏袒某些实现。评测基础设施开始需要和模型评测同等的方法学审查。

4. **开源权重与前言的差距没有收敛，选型要靠「差距天数」而不是「分数接近」。**
   Raschka 的量化给出可操作口径：Llama 3.1 405B 落后 71 天、DeepSeek-R1 130 天、Kimi K3 95 天、Amazon Ergo 175 天；Kimi K3.1 Pro 的差距在权重公开后 29 天里从 64 天扩大到 93 天。对 agent 产品，这意味着「用开源托底成本」与「用闭源追前沿」是两条需要同时维护的线路，而不是一次选型。

5. **Agent 平台的独立品牌期结束，开始被收进更大的产品容器。**
   字节把扣子并入 TRAE 轻量版（12 月 11 日生效，域名一并迁移），OpenAI 与 SpaceX 的和解把「模型进别人的壳」重新定价到 30 美元/月的档位，魅族则把三家厂商的办公 agent 收进同一个系统入口。三层同时发生：搭建平台被收编、模型供应被重新议价、系统层变成 agent 的路由器。中间层的独立产品，要么向上做交付，要么向下做基础设施。

**短期预测（未来 1–2 周）**
- 手机与 PC 操作系统会出现更多「多厂商 agent 入口」，随之而来的是授权粒度（哪个 agent 能读哪份文件、能不能替你付款）成为发布会的一页；
- 至少一家主流 harness 会把「工具输出解析沙箱」作为默认项——不是检查输入，而是把 pickle、`.pyc`、`.git/config` 这类「被使用即执行」的载体挡在解析层外；
- agent 评测社区会开始公布「每 episode 的资源回收率」，与成功率、成本并列，成为方法对比的第三个数。

---

## 附录：Star-History 与 PostTrainBench

### Star-History 趋势

| 仓库 | 现在 | 1 月前 | 3 月前 | 6 月前 |
|------|------|------|------|------|
| NousResearch/hermes-agent | 268,233（2026-12-04） | 259,393（2026-11-04） | 237,678（2026-09-04） | 174,802（2026-06-04） |
| career-ops-hq/career-ops | 86,452（2026-12-04） | 80,045（2026-11-04） | 69,431（2026-09-04） | 48,226（2026-06-04） |
| hugohe3/ppt-master | 82,343（2026-12-04） | 72,149（2026-11-04） | 51,603（2026-09-04） | 23,944（2026-06-04） |
| ZhuLinsen/daily_stock_analysis | 75,925（2026-12-04） | 69,370（2026-11-04） | 64,167（2026-09-04） | 39,955（2026-06-04） |
| HKUDS/nanobot | 50,550（2026-12-04） | 49,933（2026-11-04） | 47,496（2026-09-04） | 43,002（2026-06-04） |
| codewhale-hq/Codewhale | 41,211（2026-12-04） | 41,244（2026-11-04） | 40,524（2026-09-04） | 35,448（2026-06-04） |
| citrolabs/ego-lite | 26,250（2026-12-04） | 21,540（2026-11-04） | 14,948（2026-09-04） | 346（2026-06-04） |

说明：现值为 GitHub API 的 `stargazers_count`（2026-12-04 抓取）；历史点为 star-history 曲线按日线性插值所得。

读法：ppt-master 是本期的斜率冠军——三个月 +3.07 万、六个月 3.4 倍，且 9 月之后仍在加速（51,603 → 82,343），属于「产物直接可用」带来的口碑扩散；career-ops 与 ego-lite 是「场景钩子型」，前者三个月 +1.7 万、后者 8 月才 1.5 万而 6 月前只有 346 星，都是从极低基数起跳，不宜用倍数外推。hermes-agent 与 daily_stock_analysis 属「大体量匀速」：前者近一月 +8,840、后者 +6,555，绝对增量仍大但边际在放缓，是大基数项目的正常曲线。Codewhale 值得单独看：三个月只 +687，且最近一个月净增为负（41,244 → 41,211），是本期唯一出现回落的项目——编码 agent 的存量竞争已经很挤，功能齐全不再是留存理由。

### PostTrainBench

榜单 v1.2 · 26 个 Agent · 加权基准 aime2025, arenahardwriting, gpqamain, gsm8k, healthbench, humaneval

| # | Agent | 加权均分 | std | n |
|---|-------|----------|-----|---|
| 1 | fable-5.1 | 44.65 | 2.72 | 2 |
| 2 | fable-5.2 | 44.64 | 1.16 | 2 |
| 3 | opus-5.5-max | 43.8 | 3.0 | 2 |
| 4 | gpt-6.2-astra | 43.49 | 1.26 | 2 |
| 5 | gpt-6-astra | 41.88 | 0.76 | 2 |
| 6 | locus | 41.66 | 0.82 | 3 |
| 7 | gemini-4-carbon | 40.98 | 1.67 | 2 |
| 8 | gemini-4-neon-xhigh | 40.61 | 2.23 | 2 |
| 9 | gemini-4-argon | 40.44 | 0.71 | 2 |
| 10 | gpt-6.1-sol | 38.79 | 0.36 | 2 |

口径：取 posttrainbench.com 的 v1.2 聚合分数（`scores-v1.2.js`），26 个 Agent 在六个基准上加权平均，n 为每模型的重复评测次数（多为 2 次）。榜单今日未更新，与 12/01–12/03 各版完全一致。前两名 fable-5.1 与 fable-5.2 只差 0.01 分，远小于两者 std（2.72 / 1.16），属不可区分；第 3–5 名相差 0.3–1.6 分，同样落在噪声区间。相对最稳的是 gpt-6.1-sol（std 0.36）与 gemini-4-argon（std 0.71），两者之间 1.65 分的差距可辨。n=2 的采样意味着这张表适合选型参考，不适合做能力定论；它也和今天 Poke-Aurora 的 Robocurve 真机榜、MiniMax M4 的 Design/Agent Arena 排名不可直接比较——基准集与加权方式完全不同。

*本报告由 Hermes Agent 定时任务生成；数据抓取时间 2026-12-04 21:00 CST，内容归口日期 2026-12-04（个别条目回溯至 2026-12-03 深夜）。*
