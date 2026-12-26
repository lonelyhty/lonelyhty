# Tianyu Hu · Open-source contributions

[English profile](./README.md) · [中文主页](./README.zh-CN.md) · [All public PRs](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic&type=pullrequests)

As of **27 December 2026** in Shanghai, I’ve submitted **44 public pull requests to 28 repositories**. Maintainers merged [24](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic+is%3Amerged&type=pullrequests) across 15 repositories. Another [14 are open](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic+is%3Aopen&type=pullrequests) and [6 closed without a merge](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic+is%3Aclosed+is%3Aunmerged&type=pullrequests).

## [StarDive](https://github.com/starixs/StarDive) · Windows client and benchmarks

[13 pull requests](https://github.com/starixs/StarDive/pulls?q=is%3Apr+author%3Alonelyhty) · [8 merged](https://github.com/starixs/StarDive/pulls?q=is%3Apr+author%3Alonelyhty+is%3Amerged) · [4 open](https://github.com/starixs/StarDive/pulls?q=is%3Apr+author%3Alonelyhty+is%3Aopen) · [1 closed without merge](https://github.com/starixs/StarDive/pull/327)

These four pairs of changes landed in the upstream project. The test results below come from the original PRs.

| Area | Change and regression coverage |
| --- | --- |
| Voice input · JavaScript | [#320](https://github.com/starixs/StarDive/pull/320) and [#387](https://github.com/starixs/StarDive/pull/387) restore typing when a user cancels while microphone permission is pending. In the offline tests, the old request resolves after a new call starts. The test checks that the old track ends and the new one stays live. |
| Keyboard shortcuts · JavaScript | [#487](https://github.com/starixs/StarDive/pull/487) refreshes the shortcut preview when a modifier is released. [#541](https://github.com/starixs/StarDive/pull/541) prevents four virtual desktop shortcuts from becoming voice toggles. Simulated key events covered both recording and reloading saved preferences. |
| Model connections · Python | [#539](https://github.com/starixs/StarDive/pull/539) gives users specific guidance for an Ark 404. [#543](https://github.com/starixs/StarDive/pull/543) keeps gateway query parameters intact. A mock HTTP client checked that the model list request for `/proxy/v1/?version=2` went to `/proxy/v1/models?version=2` exactly once. |
| Benchmark reports · Python | [#328](https://github.com/starixs/StarDive/pull/328) rejects duplicate JSON keys before comparison. All 288 comparisons of valid archived reports kept the same output and exit status. [#547](https://github.com/starixs/StarDive/pull/547) extends the check to scoring and verifies the published model picks against the archive. All 16 offline regression checks passed. |

## Two earlier fixes

**[Lobsters #2053](https://github.com/lobsters/lobsters/pull/2053) · Ruby**

A short term such as `title:xz` lost its title filter. I kept the term attached to the operator, skipped the invalid full-text query and explained the length limit. The parser and model suite passed all 109 RSpec examples. [Original issue](https://github.com/lobsters/lobsters/issues/1933)

**[Logisim-evolution #2629](https://github.com/logisim-evolution/logisim-evolution/pull/2629) · Java Swing**

I added horizontal fill and scaled padding to the decimal and floating-point pin editors. This keeps the text field visible at different Windows display scales. Gradle compilation and Checkstyle passed. [Original issue](https://github.com/logisim-evolution/logisim-evolution/issues/2372)

## Developer resources

The six PRs below updated learning resources in five repositories with a combined **2,169,368 stars**.

| Repository | Stars | Merged resource updates |
| --- | ---: | --- |
| **[build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)** | ★&nbsp;571.2k | Six project links in the tutorial index [#1793](https://github.com/codecrafters-io/build-your-own-x/pull/1793) |
| **[awesome](https://github.com/sindresorhus/awesome)** | ★&nbsp;558.9k | AppImage repository link [#4229](https://github.com/sindresorhus/awesome/pull/4229) |
| **[free-programming-books](https://github.com/EbookFoundation/free-programming-books)** | ★&nbsp;404.4k | Go, JavaScript and Svelte tutorial links [#13292](https://github.com/EbookFoundation/free-programming-books/pull/13292) |
| **[awesome-python](https://github.com/vinta/awesome-python)** | ★&nbsp;342.6k | Python tool and library links [#3177](https://github.com/vinta/awesome-python/pull/3177) |
| **[project-based-learning](https://github.com/practical-tutorials/project-based-learning)** | ★&nbsp;292.4k | DigitalOcean and Scheme tutorial links [#875](https://github.com/practical-tutorials/project-based-learning/pull/875) [#876](https://github.com/practical-tutorials/project-based-learning/pull/876) |

## 中文简历摘录

- 我提交的 24 个 PR 已被 15 个仓库合并，这些仓库合计约 247 万星。其中 8 个 PR 合入 StarDive，涉及 Windows 语音输入、快捷键、模型接口和基准测试。
- 修复等待麦克风授权时取消录音仍无法打字的问题。用模拟音轨复现旧授权在新通话开始后才返回的情况，验证新通话不会被打断。
- 修复测速报告因重复 JSON 字段丢失失败记录的问题，用 288 次对比检查确认正常报告的输出和退出码保持一致。

## Merged · 24 PRs in 15 repositories

| Repository · Stars / Forks | Changes and PRs |
| --- | --- |
| [starixs/StarDive](https://github.com/starixs/StarDive)<br><sub>913 / 126</sub> | Voice cancellation, shortcut conflicts, gateway URLs, error messages and benchmark checks. [#320](https://github.com/starixs/StarDive/pull/320) [#387](https://github.com/starixs/StarDive/pull/387) [#487](https://github.com/starixs/StarDive/pull/487) [#541](https://github.com/starixs/StarDive/pull/541) [#539](https://github.com/starixs/StarDive/pull/539) [#543](https://github.com/starixs/StarDive/pull/543) [#328](https://github.com/starixs/StarDive/pull/328) [#547](https://github.com/starixs/StarDive/pull/547) |
| [lobsters/lobsters](https://github.com/lobsters/lobsters)<br><sub>4,883 / 1,002</sub> | Kept short search terms tied to the title filter and added regression tests. [#2053](https://github.com/lobsters/lobsters/pull/2053) |
| [logisim-evolution/logisim-evolution](https://github.com/logisim-evolution/logisim-evolution)<br><sub>8,076 / 1,111</sub> | Fixed clipped fields in decimal and floating-point pin editors. [#2629](https://github.com/logisim-evolution/logisim-evolution/pull/2629) |
| [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai)<br><sub>21,952 / 3,605</sub> | Updated the Ragas link in the Pydantic Evals docs. [#5759](https://github.com/pydantic/pydantic-ai/pull/5759) |
| [xLLM-AI/xllm](https://github.com/xLLM-AI/xllm)<br><sub>1,652 / 357</sub> | Fixed the license path in the Chinese README. [#1634](https://github.com/xLLM-AI/xllm/pull/1634) |
| [codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)<br><sub>571,207 / 53,215</sub> | Updated six links to point directly to the new repositories. [#1793](https://github.com/codecrafters-io/build-your-own-x/pull/1793) |
| [sindresorhus/awesome](https://github.com/sindresorhus/awesome)<br><sub>558,857 / 39,313</sub> | Updated the AppImage list link. [#4229](https://github.com/sindresorhus/awesome/pull/4229) |
| [EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books)<br><sub>404,370 / 67,424</sub> | Updated links to interactive tutorials. [#13292](https://github.com/EbookFoundation/free-programming-books/pull/13292) |
| [vinta/awesome-python](https://github.com/vinta/awesome-python)<br><sub>342,569 / 29,278</sub> | Updated repository links for Python tools. [#3177](https://github.com/vinta/awesome-python/pull/3177) |
| [practical-tutorials/project-based-learning](https://github.com/practical-tutorials/project-based-learning)<br><sub>292,365 / 36,973</sub> | Removed dead tutorials and updated DigitalOcean and Write You a Scheme links. [#875](https://github.com/practical-tutorials/project-based-learning/pull/875) [#876](https://github.com/practical-tutorials/project-based-learning/pull/876) |
| [MunGell/awesome-for-beginners](https://github.com/MunGell/awesome-for-beginners)<br><sub>92,879 / 8,113</sub> | Removed two archived projects from the JSON source. [#2034](https://github.com/MunGell/awesome-for-beginners/pull/2034) |
| [enaqx/awesome-react](https://github.com/enaqx/awesome-react)<br><sub>75,695 / 7,710</sub> | Updated links to relocated repositories. [#1736](https://github.com/enaqx/awesome-react/pull/1736) |
| [dipakkr/awesome-ai-engineering](https://github.com/dipakkr/awesome-ai-engineering)<br><sub>22,773 / 4,929</sub> | Removed dead links and updated UCI, Weaviate and Hugging Face resources. [#1498](https://github.com/dipakkr/awesome-ai-engineering/pull/1498) |
| [qazbnm456/awesome-web-security](https://github.com/qazbnm456/awesome-web-security)<br><sub>14,198 / 1,901</sub> | Fixed the GitHub Enterprise and OWASP Juice Shop links. [#182](https://github.com/qazbnm456/awesome-web-security/pull/182) [#183](https://github.com/qazbnm456/awesome-web-security/pull/183) |
| [firstcontributions/first-contributions](https://github.com/firstcontributions/first-contributions)<br><sub>57,338 / 114,637</sub> | Added my name to the contributor list as an onboarding exercise. [#118084](https://github.com/firstcontributions/first-contributions/pull/118084) |

## Open · 14 PRs in 10 repositories

| Repository · Stars / Forks | Changes and PRs |
| --- | --- |
| [starixs/StarDive](https://github.com/starixs/StarDive)<br><sub>913 / 126</sub> | Model selection, mode sync, resuming a paused call and connection checks. [#322](https://github.com/starixs/StarDive/pull/322) [#391](https://github.com/starixs/StarDive/pull/391) [#545](https://github.com/starixs/StarDive/pull/545) [#587](https://github.com/starixs/StarDive/pull/587) |
| [thu-HZML/SmartPaste](https://github.com/thu-HZML/SmartPaste)<br><sub>6 / 2</sub> | Replaced a hardcoded local Live2D path. [#131](https://github.com/thu-HZML/SmartPaste/pull/131) |
| [kalinplus/baoyan_teacher_search](https://github.com/kalinplus/baoyan_teacher_search)<br><sub>0 / 1</sub> | Aligned Scholar retry timeouts with the tests. [#1](https://github.com/kalinplus/baoyan_teacher_search/pull/1) |
| [tingyunaiai9/345-ai-assistant](https://github.com/tingyunaiai9/345-ai-assistant)<br><sub>7 / 1</sub> | Read the SerpApi key from the environment. [#1](https://github.com/tingyunaiai9/345-ai-assistant/pull/1) |
| [Goldentrii/AgentRecall-X](https://github.com/Goldentrii/AgentRecall-X)<br><sub>380 / 60</sub> | Handled sync paths across operating systems. [#19](https://github.com/Goldentrii/AgentRecall-X/pull/19) |
| [qhy991/Awesome-LLM-Kernel-Agent](https://github.com/qhy991/Awesome-LLM-Kernel-Agent)<br><sub>39 / 3</sub> | Corrected README badge and citation links. [#2](https://github.com/qhy991/Awesome-LLM-Kernel-Agent/pull/2) |
| [codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)<br><sub>571,207 / 53,215</sub> | Added a WebRTC tutorial. [#1792](https://github.com/codecrafters-io/build-your-own-x/pull/1792) |
| [Hack-with-Github/Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking)<br><sub>129,235 / 11,232</sub> | Fixed contributor profile links. [#218](https://github.com/Hack-with-Github/Awesome-Hacking/pull/218) |
| [prakhar1989/awesome-courses](https://github.com/prakhar1989/awesome-courses)<br><sub>73,928 / 8,467</sub> | Updated Cornell CS3152 and GitHub course links. [#387](https://github.com/prakhar1989/awesome-courses/pull/387) [#388](https://github.com/prakhar1989/awesome-courses/pull/388) |
| [tiimgreen/github-cheat-sheet](https://github.com/tiimgreen/github-cheat-sheet)<br><sub>61,214 / 5,490</sub> | Updated the Git and GitHub Secrets talk link. [#386](https://github.com/tiimgreen/github-cheat-sheet/pull/386) |

## Closed without merge · 6 PRs

| Repository · Stars / Forks | Changes and PRs |
| --- | --- |
| [starixs/StarDive](https://github.com/starixs/StarDive)<br><sub>913 / 126</sub> | Isolated the Windows replay test directory and specified UTF-8. [#327](https://github.com/starixs/StarDive/pull/327) |
| [ggb1267183/ai-assistant-local](https://github.com/ggb1267183/ai-assistant-local)<br><sub>0 / 1</sub> | Moved SerpApi configuration to an environment variable. [#1](https://github.com/ggb1267183/ai-assistant-local/pull/1) |
| [appwrite/appwrite](https://github.com/appwrite/appwrite)<br><sub>59,433 / 5,944</sub> | Corrected an Arabic account recovery email typo. [#12453](https://github.com/appwrite/appwrite/pull/12453) |
| [browser-use/browser-use](https://github.com/browser-use/browser-use)<br><sub>124,410 / 13,980</sub> | Updated a CLI documentation link. [#4952](https://github.com/browser-use/browser-use/pull/4952) |
| [solidjs/solid](https://github.com/solidjs/solid)<br><sub>37,291 / 1,270</sub> | Updated README supporter links. [#2734](https://github.com/solidjs/solid/pull/2734) |
| [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn)<br><sub>68,724 / 27,851</sub> | Documented an optional dependency for the progress bar. [#34167](https://github.com/scikit-learn/scikit-learn/pull/34167) |

## Repository counts

The 15 repositories that merged my PRs had **2,469,727 stars** on 27 December 2026. Including repositories with open PRs brings the total to **2,734,536 stars across 23 distinct repositories**. These counts belong to the upstream projects. StarDive and build-your-own-x each appear in both lists and count once in the combined total.
