<p align="center">
  <img src="./assets/tianyu-night.png" width="100%" alt="胡天禹 Tianyu Hu，窗外有流星划过河面，桌上的电脑显示着语音波形">
</p>

<p align="center">
  <a href="./README.md">English</a> · <strong>简体中文</strong> · <a href="#自己做的项目">个人项目</a> · <a href="./OPEN_SOURCE_RESUME.md">PR 记录</a>
</p>

你好，我是**胡天禹**。我喜欢给自己写点小工具，像选图书馆座位的 SeatFlow，还有复习 408 用的刷题小程序。最近我在给中文语音助手 StarDive 的 Windows 版修 bug。

## 我在 [StarDive](https://github.com/starixs/StarDive) 修过的两个问题

**点了「停止」，怎么还不能打字？**

刚打开麦克风，Windows 还在问你是否允许录音。这时要是改了主意，想用键盘，点完「停止」却发现输入框还是灰的。

我分别改了[单次录音](https://github.com/starixs/StarDive/pull/320)和[连续语音](https://github.com/starixs/StarDive/pull/387)的取消逻辑。现在点完就能打字。就算上一次的授权结果来得晚，程序也只会关掉旧音轨，不会打断新的对话。

**多写一个字段，成功率就从 0% 变成了 100%**

写回归测试时，我在一条失败记录里写了两遍 `"ok"`，前面是 `false`，后面是 `true`。程序只认最后一个值，原本失败的测试就算通过了。我让[比较脚本](https://github.com/starixs/StarDive/pull/328)遇到重复字段时直接报错，又给[模型推荐文件](https://github.com/starixs/StarDive/pull/547)补了离线检查。

我给 StarDive 提了 [13 个 PR](https://github.com/starixs/StarDive/pulls?q=is%3Apr+author%3Alonelyhty)，其中 [**8 个已合并**](https://github.com/starixs/StarDive/pulls?q=is%3Apr+author%3Alonelyhty+is%3Amerged)，[4 个还开着](https://github.com/starixs/StarDive/pulls?q=is%3Apr+author%3Alonelyhty+is%3Aopen)，[1 个已关闭，未合并](https://github.com/starixs/StarDive/pull/327)。

## 自己做的项目

| 项目 | 能拿来做什么 |
| --- | --- |
| **[SeatFlow 座流](https://github.com/lonelyhty/seatflow)**<br><sub>Python · Windows</sub> | 按喜好给座位排序，用本人的学习通账号预约，自动核对结果。[图文指南](https://github.com/lonelyhty/seatflow/blob/main/docs/SCHOOLS.md) |
| **[ChatGPT 批量删除](https://github.com/lonelyhty/chatgpt-batch-delete)**<br><sub>JavaScript · Edge</sub> | 按标题筛选聊天，勾选并确认后逐条删除，中途也能停下来。[下载扩展](https://github.com/lonelyhty/chatgpt-batch-delete/releases/tag/v1.0.0) |
| **[橙程旅行](https://github.com/lonelyhty/hebut-xiecheng-se24)**<br><sub>Node.js</sub> | 模拟预订网站。以旅客身份订机票，切到旅行社就能看到这笔订单。 |
| **[408 刷题](https://github.com/lonelyhty/CS408-mini-program)**<br><sub>微信小程序</sub> | 练计算机考研选择题，答完看解析。错题会单独收起来，方便重做和记笔记。 |

## 另外两处小修复

- **[Lobsters #2053](https://github.com/lobsters/lobsters/pull/2053)**　搜 `title:xz` 时，原来的 Ruby 解析器会把 `xz` 和 `title:` 拆开。改完后，它能认出这是标题搜索，也会提示关键词太短。
- **[Logisim-evolution #2629](https://github.com/logisim-evolution/logisim-evolution/pull/2629)**　在 Windows 上调大显示缩放比例后，引脚数值编辑器的输入框有时会被裁掉一截。我调整了 Java Swing 的布局和边距，让输入框能完整显示。

截至 **2026 年 12 月 26 日**，我向 28 个仓库提交了 [44 个公开 PR](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic&type=pullrequests)。其中 [**24 个已合并**](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic+is%3Amerged&type=pullrequests)，[14 个仍开放](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic+is%3Aopen&type=pullrequests)，[6 个已关闭，未合并](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic+is%3Aclosed+is%3Aunmerged&type=pullrequests)。这 24 个 PR 分布在 15 个仓库，它们一共收到了 **2,469,716 颗星**。

<details>
<summary><strong>已合并 · 24 个 PR，15 个仓库</strong></summary>

| 仓库 · Stars / Forks | 改动和 PR |
| --- | --- |
| [StarDive](https://github.com/starixs/StarDive)<br><sub>913 / 126</sub> | 修复录音取消、快捷键、网关地址和报错提示，补充基准测试检查。 [#320](https://github.com/starixs/StarDive/pull/320) [#387](https://github.com/starixs/StarDive/pull/387) [#487](https://github.com/starixs/StarDive/pull/487) [#541](https://github.com/starixs/StarDive/pull/541) [#539](https://github.com/starixs/StarDive/pull/539) [#543](https://github.com/starixs/StarDive/pull/543) [#328](https://github.com/starixs/StarDive/pull/328) [#547](https://github.com/starixs/StarDive/pull/547) |
| [lobsters](https://github.com/lobsters/lobsters)<br><sub>4,883 / 1,002</sub> | 修复短词的标题搜索，补上解析和查询测试。 [#2053](https://github.com/lobsters/lobsters/pull/2053) |
| [logisim-evolution](https://github.com/logisim-evolution/logisim-evolution)<br><sub>8,076 / 1,111</sub> | 修复十进制和浮点数输入框显示不全的问题。 [#2629](https://github.com/logisim-evolution/logisim-evolution/pull/2629) |
| [pydantic-ai](https://github.com/pydantic/pydantic-ai)<br><sub>21,952 / 3,605</sub> | 更新 Pydantic Evals 文档里的 Ragas 链接。 [#5759](https://github.com/pydantic/pydantic-ai/pull/5759) |
| [xllm](https://github.com/xLLM-AI/xllm)<br><sub>1,652 / 357</sub> | 修正中文 README 的许可证路径。 [#1634](https://github.com/xLLM-AI/xllm/pull/1634) |
| [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)<br><sub>571,199 / 53,215</sub> | 把六处链接改成仓库迁移后的地址。 [#1793](https://github.com/codecrafters-io/build-your-own-x/pull/1793) |
| [awesome](https://github.com/sindresorhus/awesome)<br><sub>558,855 / 39,313</sub> | 更新 AppImage 清单的链接。 [#4229](https://github.com/sindresorhus/awesome/pull/4229) |
| [free-programming-books](https://github.com/EbookFoundation/free-programming-books)<br><sub>404,371 / 67,424</sub> | 更新交互式编程教程的链接。 [#13292](https://github.com/EbookFoundation/free-programming-books/pull/13292) |
| [awesome-python](https://github.com/vinta/awesome-python)<br><sub>342,566 / 29,278</sub> | 更新 Python 工具的仓库地址。 [#3177](https://github.com/vinta/awesome-python/pull/3177) |
| [project-based-learning](https://github.com/practical-tutorials/project-based-learning)<br><sub>292,366 / 36,973</sub> | 移除失效教程，更新 DigitalOcean 和 Write You a Scheme 的链接。 [#875](https://github.com/practical-tutorials/project-based-learning/pull/875) [#876](https://github.com/practical-tutorials/project-based-learning/pull/876) |
| [awesome-for-beginners](https://github.com/MunGell/awesome-for-beginners)<br><sub>92,879 / 8,113</sub> | 从生成清单的 JSON 文件里移除两个已归档的项目。 [#2034](https://github.com/MunGell/awesome-for-beginners/pull/2034) |
| [awesome-react](https://github.com/enaqx/awesome-react)<br><sub>75,695 / 7,710</sub> | 更新已迁移的 React 项目链接。 [#1736](https://github.com/enaqx/awesome-react/pull/1736) |
| [awesome-ai-engineering](https://github.com/dipakkr/awesome-ai-engineering)<br><sub>22,773 / 4,929</sub> | 清理失效链接，更新 UCI、Weaviate 和 Hugging Face 资源。 [#1498](https://github.com/dipakkr/awesome-ai-engineering/pull/1498) |
| [awesome-web-security](https://github.com/qazbnm456/awesome-web-security)<br><sub>14,198 / 1,901</sub> | 修复 GitHub Enterprise 相关资料和 OWASP Juice Shop 的链接。 [#182](https://github.com/qazbnm456/awesome-web-security/pull/182) [#183](https://github.com/qazbnm456/awesome-web-security/pull/183) |
| [first-contributions](https://github.com/firstcontributions/first-contributions)<br><sub>57,338 / 114,637</sub> | 跟着入门教程把自己的名字加到贡献者名单里。 [#118084](https://github.com/firstcontributions/first-contributions/pull/118084) |

</details>

<details>
<summary><strong>仍开放 · 14 个 PR，10 个仓库</strong></summary>

| 仓库 · Stars / Forks | 改动和 PR |
| --- | --- |
| [StarDive](https://github.com/starixs/StarDive)<br><sub>913 / 126</sub> | 选择方舟模型、同步操作模式、恢复自动暂停的通话、修正连接验证提示。 [#322](https://github.com/starixs/StarDive/pull/322) [#391](https://github.com/starixs/StarDive/pull/391) [#545](https://github.com/starixs/StarDive/pull/545) [#587](https://github.com/starixs/StarDive/pull/587) |
| [SmartPaste](https://github.com/thu-HZML/SmartPaste)<br><sub>6 / 2</sub> | 去掉写死的本机 Live2D 模型路径。 [#131](https://github.com/thu-HZML/SmartPaste/pull/131) |
| [baoyan_teacher_search](https://github.com/kalinplus/baoyan_teacher_search)<br><sub>0 / 1</sub> | 按现有测试修正 Scholar 重试时的超时时间。 [#1](https://github.com/kalinplus/baoyan_teacher_search/pull/1) |
| [345-ai-assistant](https://github.com/tingyunaiai9/345-ai-assistant)<br><sub>7 / 1</sub> | 从环境变量读取 SerpApi 密钥。 [#1](https://github.com/tingyunaiai9/345-ai-assistant/pull/1) |
| [AgentRecall-X](https://github.com/Goldentrii/AgentRecall-X)<br><sub>380 / 60</sub> | 修正跨平台同步目录的路径处理。 [#19](https://github.com/Goldentrii/AgentRecall-X/pull/19) |
| [Awesome-LLM-Kernel-Agent](https://github.com/qhy991/Awesome-LLM-Kernel-Agent)<br><sub>39 / 3</sub> | 修正徽章和论文引用链接。 [#2](https://github.com/qhy991/Awesome-LLM-Kernel-Agent/pull/2) |
| [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)<br><sub>571,199 / 53,215</sub> | 补充 WebRTC 教程。 [#1792](https://github.com/codecrafters-io/build-your-own-x/pull/1792) |
| [Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking)<br><sub>129,234 / 11,232</sub> | 修复贡献者主页链接。 [#218](https://github.com/Hack-with-Github/Awesome-Hacking/pull/218) |
| [awesome-courses](https://github.com/prakhar1989/awesome-courses)<br><sub>73,927 / 8,467</sub> | 更新 Cornell CS3152 和 GitHub 课程链接。 [#387](https://github.com/prakhar1989/awesome-courses/pull/387) [#388](https://github.com/prakhar1989/awesome-courses/pull/388) |
| [github-cheat-sheet](https://github.com/tiimgreen/github-cheat-sheet)<br><sub>61,214 / 5,490</sub> | 修复 Git and GitHub Secrets 演讲链接。 [#386](https://github.com/tiimgreen/github-cheat-sheet/pull/386) |

</details>

<sub>把仍有开放 PR 的项目也算上，去重后共 23 个仓库，合计 2,734,523 颗星。 [改动和测试记录](./OPEN_SOURCE_RESUME.md)</sub>
