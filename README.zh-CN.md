<p align="center">
  <img src="./assets/tianyu-night.png" width="100%" alt="胡天禹 Tianyu Hu，窗外有流星划过河面，桌上的电脑显示着语音波形">
</p>

<p align="center">
  <a href="./README.md">English</a> · <strong>简体中文</strong> · <a href="#代码贡献">代码贡献</a> · <a href="./OPEN_SOURCE_RESUME.md">全部记录</a>
</p>

<table>
  <tr>
    <td align="center" width="320"><strong><a href="https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic+is%3Amerged&amp;type=pullrequests">24</a></strong><br><sub>已合并 PR</sub></td>
    <td align="center" width="320"><strong>15</strong><br><sub>上游仓库</sub></td>
    <td align="center" width="320"><strong>★ 247万</strong><br><sub>仓库总星数</sub></td>
  </tr>
</table>

你好，我是**胡天禹**。最近我在改进 [StarDive](https://github.com/starixs/StarDive) 的 Windows 语音输入，也给它的模型评测工具补了回归测试。之前还改过 [Lobsters](https://github.com/lobsters/lobsters/pull/2053) 的搜索逻辑，修过 [Logisim-evolution](https://github.com/logisim-evolution/logisim-evolution/pull/2629) 在 Windows 上的显示问题。

## 开源贡献精选

<table>
  <tr><th align="left" width="450">开发者资源库</th><th align="center" width="210">Stars</th><th align="center" width="300">已合并 PR</th></tr>
  <tr>
    <td><a href="https://github.com/codecrafters-io/build-your-own-x"><strong>build-your-own-x</strong></a></td>
    <td align="center">★&nbsp;571.2k</td>
    <td align="center"><a href="https://github.com/codecrafters-io/build-your-own-x/pull/1793">#1793</a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/sindresorhus/awesome"><strong>awesome</strong></a></td>
    <td align="center">★&nbsp;558.9k</td>
    <td align="center"><a href="https://github.com/sindresorhus/awesome/pull/4229">#4229</a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/EbookFoundation/free-programming-books"><strong>free-programming-books</strong></a></td>
    <td align="center">★&nbsp;404.4k</td>
    <td align="center"><a href="https://github.com/EbookFoundation/free-programming-books/pull/13292">#13292</a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/vinta/awesome-python"><strong>awesome-python</strong></a></td>
    <td align="center">★&nbsp;342.6k</td>
    <td align="center"><a href="https://github.com/vinta/awesome-python/pull/3177">#3177</a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/practical-tutorials/project-based-learning"><strong>project-based-learning</strong></a></td>
    <td align="center">★&nbsp;292.4k</td>
    <td align="center"><a href="https://github.com/practical-tutorials/project-based-learning/pull/875">#875</a> · <a href="https://github.com/practical-tutorials/project-based-learning/pull/876">#876</a></td>
  </tr>
</table>

## 代码贡献

### [StarDive](https://github.com/starixs/StarDive) · [8 个 PR 已合并](https://github.com/starixs/StarDive/pulls?q=is%3Apr+author%3Alonelyhty+is%3Amerged)

**点了「停止」，怎么还不能打字？**　`JavaScript`

Windows 还在问你是否允许录音，这时你改了主意，想用键盘。点完「停止」，输入框却还是灰的。我分别改了[单次录音](https://github.com/starixs/StarDive/pull/320)和[连续语音](https://github.com/starixs/StarDive/pull/387)的取消逻辑，现在点完就能打字。就算上一次的授权结果来得晚，也不会打断新的对话。

**成功率为什么突然变成了 100%？**　`Python`

写回归测试时，我在一条失败记录里写了两遍 `"ok"`，先是 `false`，后是 `true`。程序只认最后一个值，成功率就从 0% 跳到了 100%。我让[比较脚本](https://github.com/starixs/StarDive/pull/328)遇到重复字段时直接报错，再拿原来的报告做了 **288 次对比**，确认正常结果不受影响。我还给[模型推荐文件](https://github.com/starixs/StarDive/pull/547)补了离线检查。

### [Lobsters](https://github.com/lobsters/lobsters/pull/2053) · Ruby

搜 `title:xz` 时，解析器原来会把 `xz` 和 `title:` 拆开。我让它保留标题搜索的条件，并提示关键词太短。补上回归测试后，解析和搜索相关的 **109 个 RSpec 用例全部通过**。

### [Logisim-evolution](https://github.com/logisim-evolution/logisim-evolution/pull/2629) · Java Swing

在 Windows 上调大显示缩放比例后，引脚数值编辑器的输入框有时会被裁掉一截。我调整了布局和边距，让十进制和浮点数输入框都能完整显示。

## PR 记录

我向 28 个仓库提交了 [44 个公开 PR](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic&type=pullrequests)，其中 [14 个仍开放](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic+is%3Aopen&type=pullrequests)，[6 个已关闭，未合并](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic+is%3Aclosed+is%3Aunmerged&type=pullrequests)。

<details>
<summary><strong>已合并 · 24 个 PR，15 个仓库</strong></summary>

| 仓库 · Stars / Forks | 改动和 PR |
| --- | --- |
| [StarDive](https://github.com/starixs/StarDive)<br><sub>913 / 126</sub> | 修复录音取消、快捷键、网关地址和报错提示，补充基准测试检查。 [#320](https://github.com/starixs/StarDive/pull/320) [#387](https://github.com/starixs/StarDive/pull/387) [#487](https://github.com/starixs/StarDive/pull/487) [#541](https://github.com/starixs/StarDive/pull/541) [#539](https://github.com/starixs/StarDive/pull/539) [#543](https://github.com/starixs/StarDive/pull/543) [#328](https://github.com/starixs/StarDive/pull/328) [#547](https://github.com/starixs/StarDive/pull/547) |
| [lobsters](https://github.com/lobsters/lobsters)<br><sub>4,883 / 1,002</sub> | 修复短词的标题搜索，补上解析和查询测试。 [#2053](https://github.com/lobsters/lobsters/pull/2053) |
| [logisim-evolution](https://github.com/logisim-evolution/logisim-evolution)<br><sub>8,076 / 1,111</sub> | 修复十进制和浮点数输入框显示不全的问题。 [#2629](https://github.com/logisim-evolution/logisim-evolution/pull/2629) |
| [pydantic-ai](https://github.com/pydantic/pydantic-ai)<br><sub>21,952 / 3,605</sub> | 更新 Pydantic Evals 文档里的 Ragas 链接。 [#5759](https://github.com/pydantic/pydantic-ai/pull/5759) |
| [xllm](https://github.com/xLLM-AI/xllm)<br><sub>1,652 / 357</sub> | 修正中文 README 的许可证路径。 [#1634](https://github.com/xLLM-AI/xllm/pull/1634) |
| [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)<br><sub>571,207 / 53,215</sub> | 把六处链接改成仓库迁移后的地址。 [#1793](https://github.com/codecrafters-io/build-your-own-x/pull/1793) |
| [awesome](https://github.com/sindresorhus/awesome)<br><sub>558,857 / 39,313</sub> | 更新 AppImage 清单的链接。 [#4229](https://github.com/sindresorhus/awesome/pull/4229) |
| [free-programming-books](https://github.com/EbookFoundation/free-programming-books)<br><sub>404,370 / 67,424</sub> | 更新交互式编程教程的链接。 [#13292](https://github.com/EbookFoundation/free-programming-books/pull/13292) |
| [awesome-python](https://github.com/vinta/awesome-python)<br><sub>342,569 / 29,278</sub> | 更新 Python 工具的仓库地址。 [#3177](https://github.com/vinta/awesome-python/pull/3177) |
| [project-based-learning](https://github.com/practical-tutorials/project-based-learning)<br><sub>292,365 / 36,973</sub> | 移除失效教程，更新 DigitalOcean 和 Write You a Scheme 的链接。 [#875](https://github.com/practical-tutorials/project-based-learning/pull/875) [#876](https://github.com/practical-tutorials/project-based-learning/pull/876) |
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
| [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)<br><sub>571,207 / 53,215</sub> | 补充 WebRTC 教程。 [#1792](https://github.com/codecrafters-io/build-your-own-x/pull/1792) |
| [Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking)<br><sub>129,235 / 11,232</sub> | 修复贡献者主页链接。 [#218](https://github.com/Hack-with-Github/Awesome-Hacking/pull/218) |
| [awesome-courses](https://github.com/prakhar1989/awesome-courses)<br><sub>73,928 / 8,467</sub> | 更新 Cornell CS3152 和 GitHub 课程链接。 [#387](https://github.com/prakhar1989/awesome-courses/pull/387) [#388](https://github.com/prakhar1989/awesome-courses/pull/388) |
| [github-cheat-sheet](https://github.com/tiimgreen/github-cheat-sheet)<br><sub>61,214 / 5,490</sub> | 修复 Git and GitHub Secrets 演讲链接。 [#386](https://github.com/tiimgreen/github-cheat-sheet/pull/386) |

</details>

<sub>2026 年 12 月 27 日 · 合并过我 PR 的 15 个仓库共有 2,469,727 颗星。计入仍有开放 PR 的仓库，去重后共 23 个，合计 2,734,536 颗星。</sub>
