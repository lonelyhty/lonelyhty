<p align="center">
  <img src="./assets/tianyu-night.png" width="100%" alt="胡天禹 Tianyu Hu，窗外有流星划过河面，桌上的电脑显示着语音波形">
</p>

<p align="center">
  <a href="./README.md">English</a> · <strong>简体中文</strong>
</p>

你好，我是**胡天禹**。最近在用 JavaScript 和 Python 改进 [StarDive](https://github.com/starixs/StarDive) 的语音输入和模型评测工具。

**Windows 语音输入**

Windows 还在询问麦克风权限时，如果取消录音，输入框会一直灰着。我改了[单次录音](https://github.com/starixs/StarDive/pull/320)和[语音通话](https://github.com/starixs/StarDive/pull/387)的取消逻辑。现在点完「停止」就能继续打字，不用等授权窗口关闭。

**模型评测**

有次写测试，我在同一条记录里写了两遍 `"ok"`，先是 `false`，后是 `true`。结果，一次失败被算成了成功。我让[评测脚本](https://github.com/starixs/StarDive/pull/328)在遇到重复字段时报错，也给[模型推荐文件](https://github.com/starixs/StarDive/pull/547)补了离线检查。

我还修过 [Lobsters](https://github.com/lobsters/lobsters/pull/2053) 的搜索筛选问题，也调整过 [Logisim-evolution](https://github.com/logisim-evolution/logisim-evolution/pull/2629) 的布局，让输入框在 Windows 放大显示时不再被裁掉。

### PR 记录

<!-- profile:inventory -->

<details>
<summary>已合并 · 24 个 PR，涉及 15 个仓库</summary>

| 仓库 | 改动和 PR |
| --- | --- |
| [StarDive](https://github.com/starixs/StarDive)<br><sub>1,367 stars</sub> | [#320](https://github.com/starixs/StarDive/pull/320) 取消单次录音后立即恢复输入，丢弃迟到的音轨。<br>[#328](https://github.com/starixs/StarDive/pull/328) 比较测速报告前拒绝重复的 JSON 字段。<br>[#387](https://github.com/starixs/StarDive/pull/387) 等待麦克风授权时停止连续语音，立即恢复输入。<br>[#487](https://github.com/starixs/StarDive/pull/487) 松开修饰键时刷新快捷键预览。<br>[#539](https://github.com/starixs/StarDive/pull/539) 方舟返回 404 时提示核对模型和接入点。<br>[#541](https://github.com/starixs/StarDive/pull/541) 避免语音快捷键与 Windows 虚拟桌面快捷键冲突。<br>[#543](https://github.com/starixs/StarDive/pull/543) 查询模型列表时保留网关参数。<br>[#547](https://github.com/starixs/StarDive/pull/547) 离线核对模型推荐文件，拒绝重复评分字段。 |
| [project-based-learning](https://github.com/practical-tutorials/project-based-learning)<br><sub>292,571 stars</sub> | [#875](https://github.com/practical-tutorials/project-based-learning/pull/875) 移除失效的 Scotch 教程，更新 DigitalOcean 链接。<br>[#876](https://github.com/practical-tutorials/project-based-learning/pull/876) 更新 Write You a Scheme 仓库链接。 |
| [awesome-web-security](https://github.com/qazbnm456/awesome-web-security)<br><sub>14,203 stars</sub> | [#182](https://github.com/qazbnm456/awesome-web-security/pull/182) 修复 GitHub Enterprise 资料链接。<br>[#183](https://github.com/qazbnm456/awesome-web-security/pull/183) 更新 OWASP Juice Shop 仓库链接。 |
| [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)<br><sub>571,888 stars</sub> | [#1793](https://github.com/codecrafters-io/build-your-own-x/pull/1793) 把六处链接改成仓库迁移后的地址。 |
| [awesome-ai-engineering](https://github.com/dipakkr/awesome-ai-engineering)<br><sub>22,796 stars</sub> | [#1498](https://github.com/dipakkr/awesome-ai-engineering/pull/1498) 清理失效链接，更新 UCI、Weaviate 和 Hugging Face 资源。 |
| [free-programming-books](https://github.com/EbookFoundation/free-programming-books)<br><sub>404,547 stars</sub> | [#13292](https://github.com/EbookFoundation/free-programming-books/pull/13292) 更新交互式编程教程的链接。 |
| [awesome-react](https://github.com/enaqx/awesome-react)<br><sub>75,722 stars</sub> | [#1736](https://github.com/enaqx/awesome-react/pull/1736) 更新已迁移的 React 项目链接。 |
| [first-contributions](https://github.com/firstcontributions/first-contributions)<br><sub>57,358 stars</sub> | [#118084](https://github.com/firstcontributions/first-contributions/pull/118084) 跟着入门教程把自己的名字加到贡献者名单里。 |
| [lobsters](https://github.com/lobsters/lobsters)<br><sub>4,886 stars</sub> | [#2053](https://github.com/lobsters/lobsters/pull/2053) 修复短词的标题搜索，补上解析和查询测试。 |
| [logisim-evolution](https://github.com/logisim-evolution/logisim-evolution)<br><sub>8,088 stars</sub> | [#2629](https://github.com/logisim-evolution/logisim-evolution/pull/2629) 修复十进制和浮点数输入框显示不全的问题。 |
| [awesome-for-beginners](https://github.com/MunGell/awesome-for-beginners)<br><sub>92,976 stars</sub> | [#2034](https://github.com/MunGell/awesome-for-beginners/pull/2034) 从生成清单的 JSON 文件里移除两个已归档的项目。 |
| [pydantic-ai](https://github.com/pydantic/pydantic-ai)<br><sub>21,997 stars</sub> | [#5759](https://github.com/pydantic/pydantic-ai/pull/5759) 更新 Pydantic Evals 文档里的 Ragas 链接。 |
| [awesome](https://github.com/sindresorhus/awesome)<br><sub>560,364 stars</sub> | [#4229](https://github.com/sindresorhus/awesome/pull/4229) 更新 AppImage 清单的链接。 |
| [awesome-python](https://github.com/vinta/awesome-python)<br><sub>343,240 stars</sub> | [#3177](https://github.com/vinta/awesome-python/pull/3177) 更新 Python 工具的仓库地址。 |
| [xllm](https://github.com/xLLM-AI/xllm)<br><sub>1,655 stars</sub> | [#1634](https://github.com/xLLM-AI/xllm/pull/1634) 修正中文 README 的许可证路径。 |

</details>

<details>
<summary>仍开放 · 17 个 PR，涉及 10 个仓库</summary>

| 仓库 | 改动和 PR |
| --- | --- |
| [StarDive](https://github.com/starixs/StarDive)<br><sub>1,367 stars</sub> | [#545](https://github.com/starixs/StarDive/pull/545) 静默暂停后按快捷键恢复原通话。<br>[#587](https://github.com/starixs/StarDive/pull/587) 修改模型连接配置后清除过期的验证结果。<br>[#805](https://github.com/starixs/StarDive/pull/805) fix&#40;catalog&#41;&#58; 跳过能力字段格式异常的模型，避免列表中断或误判工具支持<br>[#807](https://github.com/starixs/StarDive/pull/807) fix&#40;providers&#41;&#58; 保留 OpenRouter 和 Vercel 网关查询参数，对齐模型列表与聊天路径<br>[#810](https://github.com/starixs/StarDive/pull/810) docs&#40;contributing&#41;&#58; 更正默认真实输入说明，修复 Windows 离线试跑命令<br>[#811](https://github.com/starixs/StarDive/pull/811) fix&#40;replay&#41;&#58; Windows 读取索引时短暂占用文件，避免新分卷无法列出<br>[#813](https://github.com/starixs/StarDive/pull/813) fix&#40;bench&#41;&#58; 导出测速摘要前核对场景，避免整组失败记录丢失后显示全通过 |
| [awesome-courses](https://github.com/prakhar1989/awesome-courses)<br><sub>74,000 stars</sub> | [#387](https://github.com/prakhar1989/awesome-courses/pull/387) 修正 Cornell CS3152 课程链接。<br>[#388](https://github.com/prakhar1989/awesome-courses/pull/388) 更新课程的 GitHub 地址。 |
| [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)<br><sub>571,888 stars</sub> | [#1792](https://github.com/codecrafters-io/build-your-own-x/pull/1792) 补充 WebRTC 教程。 |
| [AgentRecall-X](https://github.com/Goldentrii/AgentRecall-X)<br><sub>380 stars</sub> | [#19](https://github.com/Goldentrii/AgentRecall-X/pull/19) 修正跨平台同步目录的路径处理。 |
| [Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking)<br><sub>129,527 stars</sub> | [#218](https://github.com/Hack-with-Github/Awesome-Hacking/pull/218) 修复贡献者主页链接。 |
| [baoyan_teacher_search](https://github.com/kalinplus/baoyan_teacher_search)<br><sub>0 stars</sub> | [#1](https://github.com/kalinplus/baoyan_teacher_search/pull/1) 按现有测试修正 Scholar 重试时的超时时间。 |
| [Awesome-LLM-Kernel-Agent](https://github.com/qhy991/Awesome-LLM-Kernel-Agent)<br><sub>39 stars</sub> | [#2](https://github.com/qhy991/Awesome-LLM-Kernel-Agent/pull/2) 修正徽章和论文引用链接。 |
| [SmartPaste](https://github.com/thu-HZML/SmartPaste)<br><sub>6 stars</sub> | [#131](https://github.com/thu-HZML/SmartPaste/pull/131) 去掉写死的本机 Live2D 模型路径。 |
| [github-cheat-sheet](https://github.com/tiimgreen/github-cheat-sheet)<br><sub>61,280 stars</sub> | [#386](https://github.com/tiimgreen/github-cheat-sheet/pull/386) 修复 Git and GitHub Secrets 演讲链接。 |
| [345-ai-assistant](https://github.com/tingyunaiai9/345-ai-assistant)<br><sub>7 stars</sub> | [#1](https://github.com/tingyunaiai9/345-ai-assistant/pull/1) 从环境变量读取 SerpApi 密钥。 |

</details>

<!-- /profile:inventory -->

<!-- profile:summary -->

[查看全部 50 个公开 PR](./OPEN_SOURCE_RESUME.md) · <sub>更新于 2026 年 12 月 29 日</sub>

<!-- /profile:summary -->
