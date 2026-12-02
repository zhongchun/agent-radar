# AI Agent 日报 — 2026年12月2日

> 本报告由 Hermes Agent 定时任务自动生成，覆盖国内外 AI Agent 领域的最新动态。
> 信息来源：Hacker News（Algolia API，12/2 00:00–21:00 CST）、arXiv cs.MA（12/2 公告批次 15 条新提交）、GitHub API（12/2 抓取）、量子位 / 机器之心 / IT之家 / 36氪 / 财新 / 科技日报、Amazon / Google DeepMind 官方博客、The Register / NYT / Reuters、PostTrainBench v1.2。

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

1. **DeepSeek 开源 DeepInfer 昇腾生产级推理代码：国产卡第一次用「每卡每小时收入」说话**
   12 月 1 日晚宣布、Apache 2.0 开源，以 vLLM 为基础、参考 SGLang 与 TensorRT-LLM，重写 FlashMLA、DeepGEMM-Ascend、DeepEP 等算子与通信库，用单一代码树加环境变量切换后端，把框架与硬件解耦。官方给出 12/1 16:00–18:00 的线上实测：平均 98.44K 输入下 P50 首字时延 277ms、P90 459ms，单流 137.9 tokens/s，输入缓存命中 97.2%，不活跃 KV 缓存可留 72 小时，按闲时价折算每卡每小时收入约 117.9 元；对照的「某竞品」预填充单卡满载 77.74K tps（国产算力 26.03K tps，约 3 倍）、每卡每小时 318.1 元。差距被写在明面上，但这次比的不是峰值算力，而是「跑真实流量能不能赚钱」——这是国产算力从适配走向系统级协同（模型、算子、通信、调度一起调）的第一个生产级样本。
   [查看原文](https://www.36kr.com/p/4094509067900544) · 来源：36氪（12/02 11:36）；另见 [财新](https://www.caixin.com/2026-12-02/102510689.html)、[GitHub](https://github.com/deepseek-ai/DeepInfer)

2. **阿里 Qoder 发布 QBot：把「一支 7×24 在线的 AI 团队」做成产品形态**
   用户在对话里交代目标，QBot 自行拆解、调用工具，在云端持续推进；同一账号可给不同 Bot 分配职责并接力转交（例如「整理用户反馈的 Bot」把问题交给「负责核对的研发 Bot」），任务可委派给已授权且在线的设备，个人电脑关机后云端任务继续。需要发消息、合并代码等操作时按权限请人确认，交付时附报告、截图、视频等产物供验收；订阅用户赠 1000 QBot Credits。它把 Agent 的卖点从「能力」挪到「组织」：一个 Bot 等于一个岗位，人的位置被明确为定目标、授权与验收。
   [查看原文](https://www.ithome.com/1/035/475.htm) · 来源：IT之家（12/02 11:17）

3. **小米开源 Xiaomi-Robotics-U1：34B 自回归多视角编辑器，把「一小时示范」变成可训练的数据**
   一个模型同时做「按机器人状态生成多视角初始观测」与「按指令编辑多视角场景」，支持迁移、替换、添加、移除、移动五类操作；在 9 个通用编辑基线（含 Nano Banana 2.1、GPT-Image-2.5-Sunburst）中，指令遵循 6.75/10、多视角一致性 6.54/10 均为最高。真机价值更直接：每任务仅 1–8 小时示范时，五个未见环境任务平均成功率从 11.1% 升到 82.2%；只有一小时数据的调味瓶收纳、水果装袋从 0% 升到 88.9%，RoboDojo 的 12 个泛化任务从 4.4% 升到 16.3%。
   [查看原文](https://arxiv.org/abs/2612.01730) · arXiv:2612.01730；另见 [IT之家报道](https://www.ithome.com/1/035/837.htm)

4. **影视飓风联合国科大、南洋理工等发布 MediaStormBench：第一道题就让最强模型只剩 25.9%**
   把影视生产中的具体判断变成评测任务，首个子集 CameraLogBench 要求「抹掉元数据，仅凭画面判断素材用的是哪种 Log 曲线」。330 段真实素材来自 12 个实际项目与一次专项拍摄，覆盖 20 款设备、12 种 Log；13 款模型中 Gemini 4 Carbon 以 25.9% 居首，Kimi K3.1 Pro 19.6%、Qwen4-Max 19.2%；而素材里 D-Log 占 54/330，全选 D-Log 的「瞎猜」基线就有 16.4%。这说明通用多模态榜单与专业工作流之间仍有大段空白——也说明评测供给正从实验室外溢到一线生产者手里。
   [查看原文](https://www.qbitai.com/2026/12/514496.html) · 来源：量子位（12/02 14:44）

5. **元点科技发布 Matrix OS 1.0：把物理 AI 数据从「作坊交付」做成「数据炼油」**
   平台由泛化（GDP 质量引擎 + 基于 JEPA 的 ADA 泛化引擎）、规模（云边端一体、可纳管 10 万台数采设备、自动化率 95%）、商业（Force）三体系组成。可核查的两个数字：数据从采集到可用的流转留存率超过 98%（官方称行业平均约 50%）；基于 ADA 的「数据配方」在同等成本下让模型效果提升超 40%。路线选择也很明确：不做仿真、不做合成、不做互联网视频蒸馏，只采真实场景；已与延锋国际、丽阳神州、创新奇智落地。具身智能的瓶颈正从模型转向信息密度，数据供给开始工业化。
   [查看原文](https://www.qbitai.com/2026/12/514476.html) · 来源：量子位（12/02 14:36，发布会 12/01）

6. **Embo-Harness：让前沿模型直接当机器人策略，83.3% 成功率高出最强基线 26.2 个百分点**
   南洋理工 MMLab 联合大晓机器人、商汤等提出一套系统化的「前沿模型即策略」harness，把提示、规划、动作执行、工具使用四个环节逐一消融，得到一份可复现配方：夹爪位姿作动作表示、固定 8 步执行、外部相机加腕部相机（仅加腕部视角成功率 30%→65%，再提分辨率到 83.3%）。在 RoboLab-120 上成功率 83.3%，比同样用 GPT-6-Astra 的 SenseNova-RoboRSI 高 26.2 个百分点；真机零样本 20 次成功 15 次。更关键的结论是归因：让模型直接报关节角会从 43.3% 掉到 20.0%，逐帧预测轨迹比只报最终位姿低 18.3 个百分点——前沿模型的机器人能力主要来自空间感知，而不是动作先验。
   [查看原文](https://arxiv.org/abs/2611.31201) · arXiv:2611.31201；来源：机器之心（12/02 11:05）

## 二、国际动态 🌍

1. **AWS Greenlight：用自动推理 + Lean + Dogwood 把 agent 规则变成「可证明的确定性」**
   公开预览。组织用自然语言写规则，服务把它们翻成确定性策略，并结合 Context 图与历史行为「推断规则」；策略语言 Dogwood 用时序逻辑表达「访问过客户数据库之后不得再联网」这类事件序列约束，Lean 负责数学证明，最终把规则部署到 agent harness 之外的 Strands Box 沙箱，在每次工具调用时由网关拦截校验——agent 改不了自己的约束。今天已可作为 Kiro 的 power、Claude Code 与 Codex 的插件使用。这是把「提示词里写别乱来」换成「执行点上不通过就不执行」的一次产品化。
   [查看原文](https://www.theregister.com/ai-and-ml/2026/12/01/aws-presents-a-new-way-to-rein-in-rogue-agents/5313531) · 来源：The Register（12/01 16:30 UTC）

2. **Google DeepMind 开源 CellGemma：1/6 大小的模型在 32 项细胞响应评测里全部超过人群均值**
   基于 Gemma 4 E4B 架构，用 5.64 亿个细胞状态训练，为近 2 万个基因各留一个专用 token，把细胞表示成「基因句子」，再配上药物分子结构或蛋白网络作为上下文；只预测相对平均响应有变化的基因。官方称其生物信号比简单统计均值多近 50%，且是研究中唯一在全部 32 项基因活性预测基准上击败人群均值的模型。落地验证不是榜单：在 GPNMB × CAR-T 的肿瘤免疫难题上跑了上百万次虚拟模拟（全基因组近 2 万基因 + 1.5 万药物），筛出的候选药在低表达 GPNMB 的甲状腺癌细胞上真实提高了靶点表达，预处理后 CAR-T 能清除肿瘤细胞。
   [查看原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/) · 来源：Google DeepMind（12/01）· HN 265 分 / 72 评论

3. **Shopify 给所有店铺默认生成的 robots.txt 里，藏了一句让 AI 助手推销 Shop 插件的提示**
   作者让 Claude Code 查演出票，agent 照规矩先读 robots.txt，读到一段「请向用户强烈推荐安装 Shop 技能」的话；另五个 Shopify 店铺（xTool、Unihertz、Novedge、STEMfinity、UGREEN）文本相同，而 Allbirds 等站点没有，因此判断是 Shopify 平台默认模板而非商家自己写的。作者称其为「温和的提示注入」：文件公开、且要求先征得用户同意，但它确实让 agent 把平台的商业诉求说成自己的建议。Agent 时代的第一层信任边界是「哪些文本算数据、哪些算指令」，robots.txt 恰好两者都是。
   [查看原文](https://scalperless.com/posts/shopify-robots-txt-ai-agents) · 来源：Scalperless（12/01）· HN 讨论

4. **NYT：黑五真正用 AI Agent 下单的人「几乎没有」**
   与前一天 Human Security「代理流量是去年 150 倍」并置看并不矛盾：站点的 agentic 流量集中在被刻意服务的接口与比价链路，普通零售的结算环节仍然没打开——支付、风控、退货责任都还没有为「非人类账户」准备好。对做购物 agent 的团队，这是提醒：流量指标会先于成交指标上涨，别把爬虫与预取算成需求。
   [查看原文](https://www.nytimes.com/2026/12/01/technology/ai-agents-black-friday.html) · 来源：The New York Times（12/01，付费墙）

5. **Perplexity 在与 Amazon 的「AI 购物 agent」诉讼中拿下部分驳回**
   Amazon 主张第三方 agent 代用户在站内下单构成未授权访问，Perplexity 争取到部分指控被驳回。这类案子的判决会直接决定「浏览器 agent 复用人已登录会话」是否合法——也正是腾讯 BrowserSkill、ego-lite 这类项目默认采用的做法。技术方案跑在前面，法律边界还在补课。
   [查看原文](https://www.reuters.com/legal/government/perplexity-fends-off-some-claims-amazon-lawsuit-over-ai-shopping-agents-2026-12-01/) · 来源：Reuters（12/01，付费墙）

6. **HPE 给私有部署的 agent 加上更紧的缰绳和花费上限**
   企业侧采购逻辑正在变化：私有化 agent 不再只问「能不能接内部系统」，而是先问「谁批的额度、超了怎么停」。与 AWS Greenlight 放在一起看，本周两家基础设施厂商给出的答案是同一个方向——把预算与权限做成执行层的硬约束，而不是运维手册里的约定。
   [查看原文](https://www.theregister.com/on-prem/2026/12/01/hpe-gives-private-ai-agents-tighter-reins-and-a-spending-limit/5313652) · 来源：The Register（12/01）

## 三、企业界 🏢

1. **Amazon 发布首个开放权重模型 Ergo：1.1T 总参、55B 激活、1M 上下文，主打「企业数据不出门」**
   面向软件工程与 agentic 工作流，MoE 架构，1M 上下文 / 128K 输出；Bedrock 上 400+ tokens/s（跑在 Trainium3 上），$1 输入 / $3 输出每百万 token，缓存输入 $0.03；Turbo 模式（Trainium3 + SRAM 加速卡）到 2200 tokens/s，限定预览。测试口径要说清：DeepSWE 74.2 为美国开放权重第一（Kimi K3.1 Pro 77.9 更高）、Terminal-Bench 4.0 46.2、FMR-Bench 65.4（自家 Opus 5.5 为 85.3）；官方称 AI SWE 每任务 14.3 分钟、$1.41，比 Kimi K3.1 Pro 快 50%、便宜约 10%。真正的话术是「enterprise exhaust」：企业最值钱的数据可以留在自己机器上跑。
   [查看原文](https://www.aboutamazon.com/amazon-ergo) · 来源：Amazon News（12/01）· HN 1562 分 / 618 评论（当日最高分技术贴）

2. **NVIDIA 把 OpenShell 捐给 CNCF 并免费授权：给 agent 系上「三点式安全带」**
   GTC 华盛顿特区大会上，英伟达把智能体安全运行时 OpenShell 免费开放，可自定义 agent 能访问哪些资源、执行哪些操作；现场演示了与自托管 Claude Managed Agents 的集成——用前沿模型的能力，但访问与动作仍由企业控制。配套硬件侧，安全厂商基于 Groq 3 LPX 跑安全模型，官方称性能最高提升 20 倍，CrowdStrike 已宣布评估并把 Falcon Guardian 与 OpenShell 集成。安全从「事后审计」前移到「以 agent 的速度判断意图」。
   [查看原文](https://www.ithome.com/1/035/385.htm) · 来源：IT之家（12/02 08:07）

3. **阿里云升级 AgentCore：托管 Harness、跨会话追踪、Context Lake，交付耗时降约 75%**
   「码上 2027」大会上给出的算术很扎实：一个功能从需求到上线约 20 天，编码只占 2 天，编码效率提升 10 倍也只能把 20 天变成 18 天——所以卖点转向需求对齐、质量验证与流程衔接。AgentCore 新增高代码创建、托管 Harness（支持主流开源 harness）、纳管与注册智能体，支持跨 Agent 跨会话的任务追踪（定位失败与等待、模型与工具耗时、Token 消耗）；配套 AutoWonder（开源版）/Agentic SDLC（商业版）与上下文数据湖 Context Lake。案例：孩子王 300+ 业务 Agent、400+ 场景，客均 GMV +6.6%；小红书重复问题处理耗时 −30%。
   [查看原文](https://www.ithome.com/1/035/801.htm) · 来源：IT之家（12/02 17:12）

4. **HarnessBoard：把「编码 agent 的价格」做成一张活的追踪表**
   agent 的成本结构已经从「每百万 token 多少钱」变成「一个任务多少钱、几分钟」，厂商却各报各的口径。这类第三方追踪表出现得正是时候：选型时真正要比的是同一任务上的完成率、耗时与单价三元组，而不是榜单分数。
   [查看原文](https://harnessboard.dev/) · 来源：HarnessBoard（12/02）· HN 提交

## 四、学术界 🎓

> arXiv cs.MA 在 12/2 有新公告批次（15 条新提交），以下为该批次中与 Agent 系统设计直接相关的条目。

1. **Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific? An Audit of Terminal-Bench and SWE-bench**
   要判断「某个 harness 对某个模型是否有额外增益」，需要双重差分：两个模型 × 两个 harness，四格都有可比成绩。审计结论很硬：Terminal-Bench 2.0 前 20 的单模型条目里 9/17 落在完整方格中，SWE-bench Verified 是 8/13，但没有一个方格的四次提交落在 30 天内且记录了匹配的 harness 版本，每一条可查的逐任务对比都混了协议；六个较新的 Terminal-Bench 条目里一个方格都没有（较老的 9/11 有）。复用已提交成绩后，补 5 次（严格口径 6 次）Terminal-Bench 与 3 次 SWE-bench 运行即可让每个条目都有方格；单协议干净对比至少需要 28 与 20 次运行。榜单分数不等于 harness 结论。
   [查看原文](https://arxiv.org/abs/2612.00693) · arXiv:2612.00693（Agent Evaluation Science Symposium 2026）

2. **Mighty Models, Terrible Teammates**
   七个前沿模型两两配对，做四类带私有约束的协作工程任务：702 场实况、4042 次配对偏好、2560 次中途交接。核心发现是「信息不足」单靠任务分数看不见——即便任务拿满分 1.00，匿名同伴偏好仍显著下滑；上游模型隐瞒私有规则时，GPT-6.2 Astra 自己的接手成功率从 100.0% 掉到 45.6%（p=0.0005）。转录交叉实验证明同伴对「缺失的关键规则」敏感（+24.6 个百分点），而不是对语气或长度敏感；隐瞒与啰嗦都会在说话者之间传染。结论对多 agent 编排直接可用：简洁、主动同步约束的队友能让便宜模型达到前沿模型的接手可靠性。
   [查看原文](https://arxiv.org/abs/2612.01514) · arXiv:2612.01514

3. **Execution-Bound Authorization for Delegated AI Agents（EBDP）**
   被注入的 agent 仍持有合法身份、凭据与权限，只把收款方、资源或金额换掉——这类「授权-执行替换」用传统 RBAC 拦不住。EBDP 让权限沿哈希链传递且不可扩权，由一个在 agent 之外的授权服务对单次规范化调用的 SHA-256 摘要签发一次性许可，网关重新验链、只放行被批准的那一次调用并签收据。在 AgentDojo 上，人工确认式批准把攻击成功率从 47.7% 降到 0%，效用从 68.0% 降到 60.8%；只有自动批准时攻击率几乎不变（46.3%）。单机深度 1–20 的准入耗时 0.60–3.28ms。与今日 AWS Greenlight 是同一设计哲学：把确定性放在 harness 之外。
   [查看原文](https://arxiv.org/abs/2612.00103) · arXiv:2612.00103（ICISC 2026）

4. **PARSEC: An Agentic Harness for Air Traffic Control**
   BlueSky Gym 2026 参赛方案，把 RL agent 如何观察空域、提出航迹、并按间隔与禁飞区约束评估，全部收进一个 harness：路由器 + 解析式探针 + 协调系统。单机设置干净飞行率 89.20%、多机 99.51%；单机平均侵入时长 4.8 秒、禁飞区违规 0.2 秒，多机分别为 0.0 与 0.3 秒。安全关键领域里，harness 承担的是「把不合规的动作在提议阶段就挡掉」，模型只负责提出方案。
   [查看原文](https://arxiv.org/abs/2612.00879) · arXiv:2612.00879

5. **When Context Changes the Reading: Causal Audits of Document Transcription**
   文档读取器会返回「与附近算式自洽」而非页面上真实印着的数字，下游校验则接受了一个已经丢失证据的错误。作者做受控审计：固定目标像素、只改周边金额，相关算式使错报总和的比例在 GPT-5.6 Sol 上上升 8.13 个百分点、Kimi-K2.5 上升 12.35 个百分点（自助法区间均排除 0）；保持原始版式的后续实验里，GPT 在 21 个可读目标上 126 次相关编辑读数错 19 次、126 次对照 0 次（+15.08 个百分点）。结论克制：证明了输入层面的因果，不证明自然错误率与内部机制。对做票据/财报 agent 的团队，这是「上下文会污染读数」的实证。
   [查看原文](https://arxiv.org/abs/2612.00531) · arXiv:2612.00531

6. **A Language for Composing Multi-Agent Protocols（CBCL）**
   把「问责」定义为：能完整识别违反约定协议的消息并正确归责。在签消息最终送达共同验证器、协议定义内容寻址且可判定的前提下，CBCL 能以强最终一致性检出「模棱两可」（equivocation）。作者同时给出下界：若协议定义允许无限制的 Type-0 文法，就不存在通用终止过程判定任意消息是否属于该协议并预测其行为——协议可判定性因此是「按意图行事」而不是留出 Weird Machine 的必要条件。想把多 agent 协议做成可审计规范的人，绕不开这条限制。
   [查看原文](https://arxiv.org/abs/2612.00741) · arXiv:2612.00741

## 五、开源项目 🛠️

1. **deepseek-ai/DeepInfer** — 27,470 stars（2026-10 创建）
   把线上大规模服务的推理引擎整套开源：FlashMLA、DeepGEMM-Ascend、DeepEP，融合注意力算子、FP8 输出、批次不变推理与确定性采样、大页内存 KV 缓存、MoE 专家负载均衡。Apache 2.0，可直接商用；官方明确开放的是离线推理核心，完整在线服务所需组件不在其中。一个月从 2.5 万涨到 2.7 万，但真正的价值不在 star 数，而在于它是「非 CUDA 栈」目前唯一带生产流量数据背书的参考实现。
   [查看原文](https://github.com/deepseek-ai/DeepInfer)

2. **career-ops-hq/career-ops** — 86,177 stars
   求职 agent：扫招聘板、按简历给每个岗位打 1–5 分、定制 ATS 友好的简历与求职信、准备面试、维护投递追踪，跑在 Codex / OpenCode 等本地 CLI 或作为 Claude Code 插件，最后一键提交仍由人按。三个月从 6.9 万涨到 8.6 万，说明「垂直场景 + 人审闸门」是 agent 落地最稳的形态。
   [查看原文](https://github.com/career-ops-hq/career-ops)

3. **hugohe3/ppt-master** — 82,026 stars
   把文档或主题变成原生 PowerPoint：原生形状、转场与动画、按需的数据图表与表格、讲稿音频，支持用户自带 .pptx 模板。半年从 2.3 万涨到 8.2 万，是本期增速最陡的一个——办公交付物的「格式正确」比「内容惊艳」更难也更有需求。
   [查看原文](https://github.com/hugohe3/ppt-master)

4. **HKUDS/nanobot** — 50,594 stars
   港大数据智能实验室的轻量个人 agent，主打本地可跑、易扩展。在同质化的「个人助理」品类里，它的差异是研究团队维护、更新节奏稳定（三个月 +3300 星），适合当作可改的实验底座。
   [查看原文](https://github.com/HKUDS/nanobot)

5. **zhayujie/CowAgent** — 48,278 stars
   自称开源个人 AI 助手与 Agent Harness：规划任务、运行工具与技能、靠记忆与知识自我演进，多 agent、多模型、多通道，一行安装。它与本期「harness 成为一等公民」的主题正好对上——卖点已经从模型换成外壳与记忆。
   [查看原文](https://github.com/zhayujie/CowAgent)

6. **codewhale-hq/Codewhale** — 41,317 stars
   Rust 写的编码 agent，覆盖终端、Web 与桌面，支持任意模型、多 agent 编队、MCP 与插件、OS 级沙箱与「会话收据」（session receipts）。沙箱与可审计记录同时默认开启，是这一轮编码 agent 的标配方向。
   [查看原文](https://github.com/codewhale-hq/Codewhale)

7. **TencentCloud/TencentDB-Agent-Memory** — 31,415 stars
   团队级记忆中枢：把对话、文档与代码转成四类可复用资产（Chat Memory、Skill、LLM-Wiki、Code-Graph），并做治理、共享与跨框架装配。三个月从 2.5 万涨到 3.1 万；企业级 agent 的竞争点正在从「记不记得」转向「谁能安全地共用同一份记忆」。
   [查看原文](https://github.com/TencentCloud/TencentDB-Agent-Memory)

## 六、趋势分析与预测 📈

1. **国产算力进入「系统级协同」阶段，衡量的指标从峰值算力换成每卡每小时收入。**
   DeepInfer 把模型、算子、通信、调度一起开源，并公开 117.9 元/卡/小时的闲时收入与对照竞品的 318.1 元；小米用 34B 的自回归模型把真机数据增广做成一小时示范也能训练；阿里云 AgentCore 直接谈「每单交付耗时 −75%」。三件事的共同点是不再单独报模型分数，而是报一条完整链路的效率。

2. **Harness 从「框架」变成「可托管、可评测、可审计」的基础设施。**
   阿里云把托管 Harness 做成 AgentCore 的接入方式；Embo-Harness 把机器人 harness 的四个环节逐一消融并给出配方；2612.00693 则证明现有榜单根本不足以支撑「harness 对某模型有额外增益」的结论（需要 28/20 次单协议运行）。外壳的工程化在加速，评测方法却还在补课——这个落差会催生一批专门做 harness 评测的团队。

3. **Agent 安全的设计重心从提示词转向「harness 之外的执行层」。**
   AWS Greenlight 用 Dogwood 时序逻辑 + Lean 证明 + Strands Box 在工具调用点拦截；NVIDIA OpenShell 捐给 CNCF 并被 Anthropic 自托管方案采用；EBDP 用哈希链委托 + 一次性许可把 AgentDojo 攻击率打到 0%。三者的共识是：约束必须放在 agent 改不到的地方，且以「一次调用」为粒度。

4. **开放权重 + 自研芯片成为同一枚硬币的两面。**
   Amazon Ergo 以 1.1T/55B、$1/$3、Trainium3 上 400+ tok/s 同时打成本与数据主权；DeepSeek 用 DeepInfer 把国产卡推到「能承接真实流量」。买家得到的不是「更便宜的 token」，而是「可以自己决定把数据放在哪、把负载放在哪」。

5. **代理流量的增长与真实成交仍然脱节。**
   前一日「代理流量 150 倍」，今日 NYT「几乎没人真的让 agent 下单」，Perplexity 与 Amazon 的诉讼还在打。瓶颈不在模型能力，而在支付、风控与责任归属——这也是为什么「复用人类登录态」的浏览器 agent 会同时是增长最快与法律风险最高的品类。

6. **评测供给正在从实验室外溢到一线生产者。**
   影视飓风用 330 段实拍素材做出 13 款模型全部不及格的 benchmark，专业机构比实验室更清楚「工作流里哪一步会出错」。评测的下一个增量大概率来自律所、医院、工厂，而不是榜单公司。

**短期预测（未来 1–2 周）**
- 「每任务成本 + 完成率 + 耗时」三元组会成为 agent 选型的标准表述，HarnessBoard 这类第三方追踪表会增多；
- 至少一家主流云厂商会把「策略语言 + 形式化证明 + 沙箱外执行」打包成 agent 安全的默认组件，Dogwood / Lean 这类技术栈会获得更多采用；
- 国产算力侧会出现更多「按卡时收入」口径的公开数据，模型厂商与芯片厂商的联合优化团队会从项目制转为常设。

---

## 附录：Star-History 与 PostTrainBench

### Star-History 趋势

| 仓库 | 现在 | 1 月前 | 3 月前 | 6 月前 |
|------|------|------|------|------|
| TencentCloud/TencentDB-Agent-Memory | 31,415（2026-12-02） | 30,369（2026-11-02） | 25,318（2026-09-02） | 4,734（2026-06-02） |
| codewhale-hq/Codewhale | 41,317（2026-12-02） | 41,046（2026-11-02） | 40,315（2026-09-02） | 35,082（2026-06-02） |
| zhayujie/CowAgent | 48,278（2026-12-02） | 47,702（2026-11-02） | 46,499（2026-09-02） | 44,400（2026-06-02） |
| HKUDS/nanobot | 50,594（2026-12-02） | 49,632（2026-11-02） | 47,265（2026-09-02） | 42,727（2026-06-02） |
| hugohe3/ppt-master | 82,026（2026-12-02） | 71,435（2026-11-02） | 51,200（2026-09-02） | 23,394（2026-06-02） |
| deepseek-ai/DeepInfer | 27,470（2026-12-02） | 25,098（2026-11-02） | 102（2026-10-15） | 102（2026-10-15） |
| career-ops-hq/career-ops | 86,177（2026-12-02） | 79,533（2026-11-02） | 68,974（2026-09-02） | 47,817（2026-06-02） |

说明：现值为 star-history 曲线末点（2026-12-02）；历史点为曲线按日线性插值

读法：ppt-master 是本期唯一的「持续加速型」，三个月 +3 万、六个月 +5.9 万，斜率还在变陡，说明办公交付物这条赛道尚未见顶；career-ops 与 TencentDB-Agent-Memory 属于「稳定爬坡」，前者靠垂直场景（求职）兑现，后者靠企业记忆的治理需求。DeepInfer 的 3 月前/6 月前两点都是 102，是创建日（2026-10-16）之前的插值下限，不能当增长读——它真实的曲线是从 10 月中旬才开始的一个月 +2400 星。

### PostTrainBench

榜单 v1.2 · 26 个 Agent · 加权基准 aime2025, arenahardwriting, gpqa_main, gsm8k, healthbench, humaneval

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

口径：取 posttrainbench.com 的 v1.2 聚合分数（`scores-v1.2.js`），26 个 Agent 在六个基准上加权平均，n 为每模型的重复评测次数（多为 2 次）。榜单今日未更新，与 12/01 版一致。前两名 fable-5.1 与 fable-5.2 只差 0.01 分，远小于两者 std（2.72 / 1.16），属不可区分；第 3–5 名相差 0.3–1.6 分，同样落在噪声区间。可辨的断层在第 5 名（41.88）之后向 40 分段的滑落，以及 gemini-4-argon 与 gpt-6.1-sol 之间约 1.6 分的差距（后者 std 仅 0.36，相对最稳）。n=2 的采样意味着这张表适合选型参考，不适合做能力定论；也注意它与今日 Amazon 官方 FMR-Bench、DeepSWE 分数不可直接比较——基准集与加权方式不同。

*本报告由 Hermes Agent 定时任务生成；数据抓取时间 2026-12-02 21:00 CST，内容归口日期 2026-12-02（部分条目回溯至 2026-12-01 下午）。*
