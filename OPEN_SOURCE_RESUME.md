# Tianyu Hu · Open-source contributions

[English profile](./README.md) · [中文主页](./README.zh-CN.md) · [All public PRs](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic&type=pullrequests)

<!-- profile:summary -->

[50 public pull requests](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic&type=pullrequests) across 28 repositories as of 29 December 2026.

[24](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic+is%3Amerged&type=pullrequests) merged · [17](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic+is%3Aopen&type=pullrequests) open · [9](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic+is%3Aclosed+is%3Aunmerged&type=pullrequests) closed without merge

<!-- /profile:summary -->

## [StarDive](https://github.com/starixs/StarDive) · Windows client and benchmarks

<!-- profile:stardive -->

[19 pull requests](https://github.com/starixs/StarDive/pulls?q=is%3Apr+author%3Alonelyhty) · [8 merged](https://github.com/starixs/StarDive/pulls?q=is%3Apr+author%3Alonelyhty+is%3Amerged) · [7 open](https://github.com/starixs/StarDive/pulls?q=is%3Apr+author%3Alonelyhty+is%3Aopen) · [4 closed without merge](https://github.com/starixs/StarDive/pulls?q=is%3Apr+author%3Alonelyhty+is%3Aclosed+is%3Aunmerged)

<!-- /profile:stardive -->

The examples below include the regression checks I ran for each change.

| Area | Change and regression coverage |
| --- | --- |
| Voice input · JavaScript | [#320](https://github.com/starixs/StarDive/pull/320) and [#387](https://github.com/starixs/StarDive/pull/387) restore typing when a user cancels while microphone permission is pending. In the offline tests, the old request resolves after a new call starts. The test checks that the old track ends and the new one stays live. |
| Keyboard shortcuts · JavaScript | [#487](https://github.com/starixs/StarDive/pull/487) refreshes the shortcut preview when a modifier is released. [#541](https://github.com/starixs/StarDive/pull/541) prevents four virtual desktop shortcuts from becoming voice toggles. Simulated key events covered both recording and reloading saved preferences. |
| Model connections · Python | [#539](https://github.com/starixs/StarDive/pull/539) gives users specific guidance for an Ark 404. [#543](https://github.com/starixs/StarDive/pull/543) keeps gateway query parameters intact. A mock HTTP client checked that the model list request for `/proxy/v1/?version=2` went to `/proxy/v1/models?version=2` exactly once. |
| Benchmark reports · Python | [#328](https://github.com/starixs/StarDive/pull/328) rejects duplicate JSON keys before comparison. All 288 comparisons of valid archived reports kept the same output and exit status. [#547](https://github.com/starixs/StarDive/pull/547) extends the check to scoring and verifies the published model picks against the archive. All 16 offline regression checks passed. |

## Lobsters and Logisim-evolution

**[Lobsters #2053](https://github.com/lobsters/lobsters/pull/2053) · Ruby**

A short term such as `title:xz` lost its title filter. I kept the term attached to the operator, skipped the invalid full-text query and explained the length limit. The parser and model suite passed all 109 RSpec examples. [Original issue](https://github.com/lobsters/lobsters/issues/1933)

**[Logisim-evolution #2629](https://github.com/logisim-evolution/logisim-evolution/pull/2629) · Java Swing**

I added horizontal fill and scaled padding to the decimal and floating-point pin editors. This keeps the text field visible at different Windows display scales. Gradle compilation and Checkstyle passed. [Original issue](https://github.com/logisim-evolution/logisim-evolution/issues/2372)

## 中文摘要

- 修复等待麦克风授权时取消录音仍无法打字的问题。用模拟音轨复现旧授权在新通话开始后才返回的情况，验证新通话不会被打断。
- 修复测速报告因重复 JSON 字段丢失失败记录的问题，用 288 次对比检查确认正常报告的输出和退出码保持一致。

<!-- profile:inventory -->

## 24 merged across 15 repositories

| Repository | Changes and PRs |
| --- | --- |
| [starixs/StarDive](https://github.com/starixs/StarDive)<br><sub>1,367 stars · 171 forks</sub> | [#320](https://github.com/starixs/StarDive/pull/320) Release the text box on cancelling dictation and discard late audio tracks.<br>[#328](https://github.com/starixs/StarDive/pull/328) Reject duplicate JSON keys before comparing benchmark reports.<br>[#387](https://github.com/starixs/StarDive/pull/387) Restore typing when a call is cancelled before microphone access is granted.<br>[#487](https://github.com/starixs/StarDive/pull/487) Refresh the shortcut preview when a modifier is released.<br>[#539](https://github.com/starixs/StarDive/pull/539) Show a specific hint for Ark 404 responses.<br>[#541](https://github.com/starixs/StarDive/pull/541) Prevent voice shortcuts from conflicting with Windows virtual desktops.<br>[#543](https://github.com/starixs/StarDive/pull/543) Preserve gateway query parameters when checking the model list.<br>[#547](https://github.com/starixs/StarDive/pull/547) Verify published model picks offline and reject duplicate scoring keys. |
| [practical-tutorials/project-based-learning](https://github.com/practical-tutorials/project-based-learning)<br><sub>292,571 stars · 36,999 forks</sub> | [#875](https://github.com/practical-tutorials/project-based-learning/pull/875) Remove dead Scotch tutorials and update DigitalOcean links.<br>[#876](https://github.com/practical-tutorials/project-based-learning/pull/876) Update the Write You a Scheme repository link. |
| [qazbnm456/awesome-web-security](https://github.com/qazbnm456/awesome-web-security)<br><sub>14,203 stars · 1,906 forks</sub> | [#182](https://github.com/qazbnm456/awesome-web-security/pull/182) Repair the GitHub Enterprise resource link.<br>[#183](https://github.com/qazbnm456/awesome-web-security/pull/183) Update the OWASP Juice Shop repository link. |
| [codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)<br><sub>571,888 stars · 53,275 forks</sub> | [#1793](https://github.com/codecrafters-io/build-your-own-x/pull/1793) Updated six links to point directly to the new repositories. |
| [dipakkr/awesome-ai-engineering](https://github.com/dipakkr/awesome-ai-engineering)<br><sub>22,796 stars · 4,937 forks</sub> | [#1498](https://github.com/dipakkr/awesome-ai-engineering/pull/1498) Removed dead links and updated UCI, Weaviate and Hugging Face resources. |
| [EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books)<br><sub>404,547 stars · 67,462 forks</sub> | [#13292](https://github.com/EbookFoundation/free-programming-books/pull/13292) Updated links to interactive tutorials. |
| [enaqx/awesome-react](https://github.com/enaqx/awesome-react)<br><sub>75,722 stars · 7,714 forks</sub> | [#1736](https://github.com/enaqx/awesome-react/pull/1736) Updated links to relocated repositories. |
| [firstcontributions/first-contributions](https://github.com/firstcontributions/first-contributions)<br><sub>57,358 stars · 114,814 forks</sub> | [#118084](https://github.com/firstcontributions/first-contributions/pull/118084) Added my name to the contributor list as an onboarding exercise. |
| [lobsters/lobsters](https://github.com/lobsters/lobsters)<br><sub>4,886 stars · 1,004 forks</sub> | [#2053](https://github.com/lobsters/lobsters/pull/2053) Kept short search terms tied to the title filter and added regression tests. |
| [logisim-evolution/logisim-evolution](https://github.com/logisim-evolution/logisim-evolution)<br><sub>8,088 stars · 1,113 forks</sub> | [#2629](https://github.com/logisim-evolution/logisim-evolution/pull/2629) Fixed clipped fields in decimal and floating-point pin editors. |
| [MunGell/awesome-for-beginners](https://github.com/MunGell/awesome-for-beginners)<br><sub>92,976 stars · 8,123 forks</sub> | [#2034](https://github.com/MunGell/awesome-for-beginners/pull/2034) Removed two archived projects from the JSON source. |
| [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai)<br><sub>21,997 stars · 3,648 forks</sub> | [#5759](https://github.com/pydantic/pydantic-ai/pull/5759) Updated the Ragas link in the Pydantic Evals docs. |
| [sindresorhus/awesome](https://github.com/sindresorhus/awesome)<br><sub>560,364 stars · 39,393 forks</sub> | [#4229](https://github.com/sindresorhus/awesome/pull/4229) Updated the AppImage list link. |
| [vinta/awesome-python](https://github.com/vinta/awesome-python)<br><sub>343,240 stars · 29,292 forks</sub> | [#3177](https://github.com/vinta/awesome-python/pull/3177) Updated repository links for Python tools. |
| [xLLM-AI/xllm](https://github.com/xLLM-AI/xllm)<br><sub>1,655 stars · 360 forks</sub> | [#1634](https://github.com/xLLM-AI/xllm/pull/1634) Fixed the license path in the Chinese README. |

## 17 open across 10 repositories

| Repository | Changes and PRs |
| --- | --- |
| [starixs/StarDive](https://github.com/starixs/StarDive)<br><sub>1,367 stars · 171 forks</sub> | [#545](https://github.com/starixs/StarDive/pull/545) Resume the same call after an automatic pause.<br>[#587](https://github.com/starixs/StarDive/pull/587) Clear stale results when model connection settings change.<br>[#805](https://github.com/starixs/StarDive/pull/805) fix&#40;catalog&#41;&#58; 跳过能力字段格式异常的模型，避免列表中断或误判工具支持<br>[#807](https://github.com/starixs/StarDive/pull/807) fix&#40;providers&#41;&#58; 保留 OpenRouter 和 Vercel 网关查询参数，对齐模型列表与聊天路径<br>[#810](https://github.com/starixs/StarDive/pull/810) docs&#40;contributing&#41;&#58; 更正默认真实输入说明，修复 Windows 离线试跑命令<br>[#811](https://github.com/starixs/StarDive/pull/811) fix&#40;replay&#41;&#58; Windows 读取索引时短暂占用文件，避免新分卷无法列出<br>[#813](https://github.com/starixs/StarDive/pull/813) fix&#40;bench&#41;&#58; 导出测速摘要前核对场景，避免整组失败记录丢失后显示全通过 |
| [prakhar1989/awesome-courses](https://github.com/prakhar1989/awesome-courses)<br><sub>74,000 stars · 8,463 forks</sub> | [#387](https://github.com/prakhar1989/awesome-courses/pull/387) Correct the Cornell CS3152 course links.<br>[#388](https://github.com/prakhar1989/awesome-courses/pull/388) Update the canonical GitHub course links. |
| [codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)<br><sub>571,888 stars · 53,275 forks</sub> | [#1792](https://github.com/codecrafters-io/build-your-own-x/pull/1792) Added a WebRTC tutorial. |
| [Goldentrii/AgentRecall-X](https://github.com/Goldentrii/AgentRecall-X)<br><sub>380 stars · 60 forks</sub> | [#19](https://github.com/Goldentrii/AgentRecall-X/pull/19) Handled sync paths across operating systems. |
| [Hack-with-Github/Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking)<br><sub>129,527 stars · 11,254 forks</sub> | [#218](https://github.com/Hack-with-Github/Awesome-Hacking/pull/218) Fixed contributor profile links. |
| [kalinplus/baoyan_teacher_search](https://github.com/kalinplus/baoyan_teacher_search)<br><sub>0 stars · 1 fork</sub> | [#1](https://github.com/kalinplus/baoyan_teacher_search/pull/1) Aligned Scholar retry timeouts with the tests. |
| [qhy991/Awesome-LLM-Kernel-Agent](https://github.com/qhy991/Awesome-LLM-Kernel-Agent)<br><sub>39 stars · 3 forks</sub> | [#2](https://github.com/qhy991/Awesome-LLM-Kernel-Agent/pull/2) Corrected README badge and citation links. |
| [thu-HZML/SmartPaste](https://github.com/thu-HZML/SmartPaste)<br><sub>6 stars · 2 forks</sub> | [#131](https://github.com/thu-HZML/SmartPaste/pull/131) Replaced a hardcoded local Live2D path. |
| [tiimgreen/github-cheat-sheet](https://github.com/tiimgreen/github-cheat-sheet)<br><sub>61,280 stars · 5,490 forks</sub> | [#386](https://github.com/tiimgreen/github-cheat-sheet/pull/386) Updated the Git and GitHub Secrets talk link. |
| [tingyunaiai9/345-ai-assistant](https://github.com/tingyunaiai9/345-ai-assistant)<br><sub>7 stars · 1 fork</sub> | [#1](https://github.com/tingyunaiai9/345-ai-assistant/pull/1) Read the SerpApi key from the environment. |

## 9 closed without merge across 6 repositories

| Repository | Changes and PRs |
| --- | --- |
| [starixs/StarDive](https://github.com/starixs/StarDive)<br><sub>1,367 stars · 171 forks</sub> | [#322](https://github.com/starixs/StarDive/pull/322) Select and validate an Ark model or endpoint in the Windows source build.<br>[#327](https://github.com/starixs/StarDive/pull/327) Isolate the Windows replay test directory and specify UTF-8.<br>[#391](https://github.com/starixs/StarDive/pull/391) Keep the quick menu and settings in sync when changing modes.<br>[#809](https://github.com/starixs/StarDive/pull/809) fix&#40;ci&#41;&#58; 修复单屏改造后主线 Ruff 与两个 Rust 工作区的格式检查 |
| [appwrite/appwrite](https://github.com/appwrite/appwrite)<br><sub>59,549 stars · 5,956 forks</sub> | [#12453](https://github.com/appwrite/appwrite/pull/12453) Corrected an Arabic account recovery email typo. |
| [browser-use/browser-use](https://github.com/browser-use/browser-use)<br><sub>124,607 stars · 14,018 forks</sub> | [#4952](https://github.com/browser-use/browser-use/pull/4952) Updated a CLI documentation link. |
| [ggb1267183/ai-assistant-local](https://github.com/ggb1267183/ai-assistant-local)<br><sub>0 stars · 1 fork</sub> | [#1](https://github.com/ggb1267183/ai-assistant-local/pull/1) Moved SerpApi configuration to an environment variable. |
| [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn)<br><sub>68,788 stars · 27,869 forks</sub> | [#34167](https://github.com/scikit-learn/scikit-learn/pull/34167) Documented an optional dependency for the progress bar. |
| [solidjs/solid](https://github.com/solidjs/solid)<br><sub>37,303 stars · 1,283 forks</sub> | [#2734](https://github.com/solidjs/solid/pull/2734) Updated README supporter links. |

<!-- /profile:inventory -->

## About the numbers

<!-- profile:stars -->

Star and fork counts belong to the repositories listed above. The 15 upstream repositories that merged my PRs have 2,473,658 stars in total, counting each repository once.

<!-- /profile:stars -->
