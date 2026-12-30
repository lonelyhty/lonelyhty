<p align="center">
  <img src="./assets/tianyu-night.png" width="100%" alt="胡天禹 Tianyu Hu，窗外有流星划过河面，桌上的电脑显示着语音波形">
</p>

<p align="center">
  <a href="./README.md">English</a> · <strong>简体中文</strong>
</p>

你好，我是**胡天禹**。我喜欢做网页小游戏，给自己写些顺手的小工具，也经常给开源项目提 PR。平时用得最多的是 JavaScript 和 Python。

**个人作品集** [738005.xyz](https://738005.xyz/)　·　**抖音** [胡帅某](https://www.douyin.com/user/MS4wLjABAAAAvuPnVSOnUowtqw98djzm4hc64mGQhmO3B5L534CK2V7tgM-b0yu4a2hfslCjxWQV)

### 平时喜欢做什么

**网页小游戏。** 作品集里的《云际之城》和《浪行者》都能直接在浏览器里玩。做游戏时，我最喜欢琢磨操作手感。比如角色还差几帧才落地，玩家就按了跳跃键，游戏该把这次输入记多久？时间太短，明明按了却没跳。时间太长，角色又会莫名其妙多跳一下。

**日常小工具。** 我做过刷计算机考研 408 真题的小程序，也写过整理历史对话的浏览器扩展。给扩展加批量操作时，我希望点确认前能看清选中了哪些对话，执行到一半也能随时停下来。

### 开源贡献

#### [StarDive](https://github.com/starixs/StarDive)

StarDive 是一款可以用语音控制电脑的桌面助手。我主要用 JavaScript 改进 Windows 客户端，用 Python 完善模型评测工具。遇到 bug 时，我喜欢先找个尽可能简单的例子复现它，再把这个例子写成回归测试。

- **迟到的麦克风授权。** Windows 还在询问麦克风权限时，取消[单次录音](https://github.com/starixs/StarDive/pull/320)或[语音通话](https://github.com/starixs/StarDive/pull/387)会导致输入框一直锁着。我修复了取消逻辑，还在测试里故意让旧授权等到新通话开始后才返回，确认只有旧音轨会停止。
- **回放列表里少了一段录音。** 录音已经写好了，但 Windows 上的读取程序短暂占用了索引文件，列表没能更新。我给[索引替换加了有限次重试](https://github.com/starixs/StarDive/pull/811)，也验证了文件一直被占用时原索引仍然完整。
- **评测报告里消失的 30 次失败。** 从报告副本中删掉一组场景，结果就从 `120/150` 变成了 `120/120`。我让[导出程序先核对测试计划](https://github.com/starixs/StarDive/pull/813)，再用 14 份已发布报告做回归，确认生成的 26 份摘要与原来逐字节一致。

<!-- profile:project -->

<sub>StarDive · <a href="https://github.com/starixs/StarDive/pulls?q=is%3Apr+author%3Alonelyhty+is%3Amerged">12 个 PR 已合并</a> · 2026 年 12 月进入贡献者前十</sub>

<!-- /profile:project -->

#### 其他贡献

- **[Lobsters](https://github.com/lobsters/lobsters/pull/2053) · Ruby** — 搜 `title:xz` 时，解析器会丢掉标题筛选条件。我让它保留这个条件，并提示用户关键词太短。
- **[Logisim-evolution](https://github.com/logisim-evolution/logisim-evolution/pull/2629) · Java Swing** — 在 Windows 上调大显示缩放比例后，引脚编辑器的输入框会被裁掉一截。我调整了布局和边距，让十进制和浮点数输入框都能完整显示。

### PR 记录

<!-- profile:inventory -->

<details>
<summary>已合并 · 28 个 PR，涉及 15 个仓库</summary>

| 仓库 | 改动和 PR |
| --- | --- |
| [StarDive](https://github.com/starixs/StarDive)<br><sub>1,435 stars</sub> | [#320](https://github.com/starixs/StarDive/pull/320) 取消单次录音后立即恢复输入，丢弃迟到的音轨。<br>[#328](https://github.com/starixs/StarDive/pull/328) 比较测速报告前拒绝重复的 JSON 字段。<br>[#387](https://github.com/starixs/StarDive/pull/387) 等待麦克风授权时停止连续语音，立即恢复输入。<br>[#487](https://github.com/starixs/StarDive/pull/487) 松开修饰键时刷新快捷键预览。<br>[#539](https://github.com/starixs/StarDive/pull/539) 方舟返回 404 时提示核对模型和接入点。<br>[#541](https://github.com/starixs/StarDive/pull/541) 避免语音快捷键与 Windows 虚拟桌面快捷键冲突。<br>[#543](https://github.com/starixs/StarDive/pull/543) 查询模型列表时保留网关参数。<br>[#547](https://github.com/starixs/StarDive/pull/547) 离线核对模型推荐文件，拒绝重复评分字段。<br>[#805](https://github.com/starixs/StarDive/pull/805) 跳过能力字段异常的模型，保留正常条目，避免误判工具支持。<br>[#810](https://github.com/starixs/StarDive/pull/810) 更正默认输入行为的说明，修复 Windows 离线试跑命令。<br>[#811](https://github.com/starixs/StarDive/pull/811) Windows 回放索引短暂被占用时重试更新，避免新分卷不显示。<br>[#813](https://github.com/starixs/StarDive/pull/813) 评测导出和对比前检查缺失的场景和点击用例。 |
| [project-based-learning](https://github.com/practical-tutorials/project-based-learning)<br><sub>292,616 stars</sub> | [#875](https://github.com/practical-tutorials/project-based-learning/pull/875) 移除失效的 Scotch 教程，更新 DigitalOcean 链接。<br>[#876](https://github.com/practical-tutorials/project-based-learning/pull/876) 更新 Write You a Scheme 仓库链接。 |
| [awesome-web-security](https://github.com/qazbnm456/awesome-web-security)<br><sub>14,206 stars</sub> | [#182](https://github.com/qazbnm456/awesome-web-security/pull/182) 修复 GitHub Enterprise 资料链接。<br>[#183](https://github.com/qazbnm456/awesome-web-security/pull/183) 更新 OWASP Juice Shop 仓库链接。 |
| [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)<br><sub>572,105 stars</sub> | [#1793](https://github.com/codecrafters-io/build-your-own-x/pull/1793) 把六处链接改成仓库迁移后的地址。 |
| [awesome-ai-engineering](https://github.com/dipakkr/awesome-ai-engineering)<br><sub>22,800 stars</sub> | [#1498](https://github.com/dipakkr/awesome-ai-engineering/pull/1498) 清理失效链接，更新 UCI、Weaviate 和 Hugging Face 资源。 |
| [free-programming-books](https://github.com/EbookFoundation/free-programming-books)<br><sub>404,576 stars</sub> | [#13292](https://github.com/EbookFoundation/free-programming-books/pull/13292) 更新交互式编程教程的链接。 |
| [awesome-react](https://github.com/enaqx/awesome-react)<br><sub>75,727 stars</sub> | [#1736](https://github.com/enaqx/awesome-react/pull/1736) 更新已迁移的 React 项目链接。 |
| [first-contributions](https://github.com/firstcontributions/first-contributions)<br><sub>57,376 stars</sub> | [#118084](https://github.com/firstcontributions/first-contributions/pull/118084) 跟着入门教程把自己的名字加到贡献者名单里。 |
| [lobsters](https://github.com/lobsters/lobsters)<br><sub>4,887 stars</sub> | [#2053](https://github.com/lobsters/lobsters/pull/2053) 修复短词的标题搜索，补上解析和查询测试。 |
| [logisim-evolution](https://github.com/logisim-evolution/logisim-evolution)<br><sub>8,090 stars</sub> | [#2629](https://github.com/logisim-evolution/logisim-evolution/pull/2629) 修复十进制和浮点数输入框显示不全的问题。 |
| [awesome-for-beginners](https://github.com/MunGell/awesome-for-beginners)<br><sub>93,002 stars</sub> | [#2034](https://github.com/MunGell/awesome-for-beginners/pull/2034) 从生成清单的 JSON 文件里移除两个已归档的项目。 |
| [pydantic-ai](https://github.com/pydantic/pydantic-ai)<br><sub>22,006 stars</sub> | [#5759](https://github.com/pydantic/pydantic-ai/pull/5759) 更新 Pydantic Evals 文档里的 Ragas 链接。 |
| [awesome](https://github.com/sindresorhus/awesome)<br><sub>560,883 stars</sub> | [#4229](https://github.com/sindresorhus/awesome/pull/4229) 更新 AppImage 清单的链接。 |
| [awesome-python](https://github.com/vinta/awesome-python)<br><sub>343,454 stars</sub> | [#3177](https://github.com/vinta/awesome-python/pull/3177) 更新 Python 工具的仓库地址。 |
| [xllm](https://github.com/xLLM-AI/xllm)<br><sub>1,655 stars</sub> | [#1634](https://github.com/xLLM-AI/xllm/pull/1634) 修正中文 README 的许可证路径。 |

</details>

<details>
<summary>仍开放 · 23 个 PR，涉及 10 个仓库</summary>

| 仓库 | 改动和 PR |
| --- | --- |
| [StarDive](https://github.com/starixs/StarDive)<br><sub>1,435 stars</sub> | [#545](https://github.com/starixs/StarDive/pull/545) 静默暂停后按快捷键恢复原通话。<br>[#587](https://github.com/starixs/StarDive/pull/587) 修改模型连接配置后清除过期的验证结果。<br>[#807](https://github.com/starixs/StarDive/pull/807) 让模型列表和聊天请求都保留网关查询参数。<br>[#822](https://github.com/starixs/StarDive/pull/822) 显示自定义接口主机，避免把远程 Ollama 当作本机服务。<br>[#823](https://github.com/starixs/StarDive/pull/823) 分平台验证用户拒绝确认后没有执行插入操作。<br>[#824](https://github.com/starixs/StarDive/pull/824) 列出或刷新模型前校验缓存时间戳。<br>[#827](https://github.com/starixs/StarDive/pull/827) 用量统计异常时保留流式回复，分别校验输入和输出计数。<br>[#829](https://github.com/starixs/StarDive/pull/829) 直接核对 SQLite 权限记录，避免中文 Windows 环境下的解码错误。<br>[#832](https://github.com/starixs/StarDive/pull/832) 验证等待语音期间任务或画面变化会让排队的点击失效。<br>[#835](https://github.com/starixs/StarDive/pull/835) 在无权创建符号链接的 Windows 环境中也检查日志写入被拒绝的情况。<br>[#836](https://github.com/starixs/StarDive/pull/836) 测量 OpenAI Responses 首字耗时时跳过空文本片段。<br>[#837](https://github.com/starixs/StarDive/pull/837) 区分免费与价格未知的模型，同价时按设置顺序选择。<br>[#838](https://github.com/starixs/StarDive/pull/838) 汇总 Windows 轮转日志时优先保留各组件的最新错误。 |
| [awesome-courses](https://github.com/prakhar1989/awesome-courses)<br><sub>74,015 stars</sub> | [#387](https://github.com/prakhar1989/awesome-courses/pull/387) 修正 Cornell CS3152 课程链接。<br>[#388](https://github.com/prakhar1989/awesome-courses/pull/388) 更新课程的 GitHub 地址。 |
| [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)<br><sub>572,105 stars</sub> | [#1792](https://github.com/codecrafters-io/build-your-own-x/pull/1792) 补充 WebRTC 教程。 |
| [AgentRecall-X](https://github.com/Goldentrii/AgentRecall-X)<br><sub>380 stars</sub> | [#19](https://github.com/Goldentrii/AgentRecall-X/pull/19) 修正跨平台同步目录的路径处理。 |
| [Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking)<br><sub>129,590 stars</sub> | [#218](https://github.com/Hack-with-Github/Awesome-Hacking/pull/218) 修复贡献者主页链接。 |
| [baoyan_teacher_search](https://github.com/kalinplus/baoyan_teacher_search)<br><sub>0 stars</sub> | [#1](https://github.com/kalinplus/baoyan_teacher_search/pull/1) 按现有测试修正 Scholar 重试时的超时时间。 |
| [Awesome-LLM-Kernel-Agent](https://github.com/qhy991/Awesome-LLM-Kernel-Agent)<br><sub>40 stars</sub> | [#2](https://github.com/qhy991/Awesome-LLM-Kernel-Agent/pull/2) 修正徽章和论文引用链接。 |
| [SmartPaste](https://github.com/thu-HZML/SmartPaste)<br><sub>6 stars</sub> | [#131](https://github.com/thu-HZML/SmartPaste/pull/131) 去掉写死的本机 Live2D 模型路径。 |
| [github-cheat-sheet](https://github.com/tiimgreen/github-cheat-sheet)<br><sub>61,298 stars</sub> | [#386](https://github.com/tiimgreen/github-cheat-sheet/pull/386) 修复 Git and GitHub Secrets 演讲链接。 |
| [345-ai-assistant](https://github.com/tingyunaiai9/345-ai-assistant)<br><sub>7 stars</sub> | [#1](https://github.com/tingyunaiai9/345-ai-assistant/pull/1) 从环境变量读取 SerpApi 密钥。 |

</details>

<!-- /profile:inventory -->

<!-- profile:summary -->

[查看全部 60 个公开 PR](./OPEN_SOURCE_RESUME.md) · <sub>更新于 2026 年 12 月 30 日</sub>

<!-- /profile:summary -->
