<p align="center">
  <img src="./assets/tianyu-night.png" width="100%" alt="Tianyu Hu — a shooting star over the river and a voice waveform on a laptop">
</p>

<p align="center">
  <strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a>
</p>

Hi, I’m **Tianyu Hu** (胡天禹). I like making small browser games, building tools for everyday tasks, and contributing to open source. I mostly write JavaScript and Python.

**Portfolio** [738005.xyz](https://738005.xyz/)　·　**Douyin** [胡帅某](https://www.douyin.com/user/MS4wLjABAAAAvuPnVSOnUowtqw98djzm4hc64mGQhmO3B5L534CK2V7tgM-b0yu4a2hfslCjxWQV)

### What I like to build

**Browser games.** You can play *AEROCITY* and *WaveRider* on my site. My favorite part of making games is tuning how the controls feel. Say you press jump a few frames before landing. How long should the game remember that input? Too short and it feels like the game ignored you. Too long and you get a surprise second jump.

**Small tools.** I’ve worked on a study app for computer science exams and a browser extension for managing old chats. For the extension, I wanted to see exactly which conversations I’d selected before confirming a batch and to be able to stop it halfway through.

### Open source

#### [StarDive](https://github.com/starixs/StarDive)

StarDive lets you control your desktop by voice. I work on the Windows client in JavaScript and the model evaluation tools in Python. I usually start with the smallest example that reproduces a bug, then turn it into a regression test.

- **Voice input.** Cancelling [dictation](https://github.com/starixs/StarDive/pull/320) or a [voice call](https://github.com/starixs/StarDive/pull/387) while Windows was asking for microphone access left the text box locked. My test starts a second call before the first permission request returns, then checks that only the old audio track stops.
- **Replay files.** A brief file lock could leave a new recording missing from the replay index. I [added a bounded retry](https://github.com/starixs/StarDive/pull/811) and verified that a persistent lock leaves the original index intact.
- **Model benchmarks.** Removing one scenario from a copy of a report made the score jump from `120/150` to `120/120`. I [added a check against the test plan](https://github.com/starixs/StarDive/pull/813) and verified that all 26 summaries from 14 published reports stayed byte-for-byte identical.

<!-- profile:project -->

<sub>StarDive · <a href="https://github.com/starixs/StarDive/pulls?q=is%3Apr+author%3Alonelyhty+is%3Amerged">12 merged PRs</a> · Became a top 10 contributor in December 2026</sub>

<!-- /profile:project -->

#### Other contributions

- **[Lobsters](https://github.com/lobsters/lobsters/pull/2053) · Ruby** — Searching for `title:xz` lost the title filter. I kept the filter attached to the term and added a message explaining why the query was too short.
- **[Logisim-evolution](https://github.com/logisim-evolution/logisim-evolution/pull/2629) · Java Swing** — I adjusted the layout of two pin editors so the input fields stay visible when Windows scales up the display.

### Pull requests

<!-- profile:inventory -->

<details>
<summary>28 merged across 15 repositories</summary>

| Repository | Changes and PRs |
| --- | --- |
| [StarDive](https://github.com/starixs/StarDive)<br><sub>1,456 stars</sub> | [#320](https://github.com/starixs/StarDive/pull/320) Release the text box on cancelling dictation and discard late audio tracks.<br>[#328](https://github.com/starixs/StarDive/pull/328) Reject duplicate JSON keys before comparing benchmark reports.<br>[#387](https://github.com/starixs/StarDive/pull/387) Restore typing when a call is cancelled before microphone access is granted.<br>[#487](https://github.com/starixs/StarDive/pull/487) Refresh the shortcut preview when a modifier is released.<br>[#539](https://github.com/starixs/StarDive/pull/539) Show a specific hint for Ark 404 responses.<br>[#541](https://github.com/starixs/StarDive/pull/541) Prevent voice shortcuts from conflicting with Windows virtual desktops.<br>[#543](https://github.com/starixs/StarDive/pull/543) Preserve gateway query parameters when checking the model list.<br>[#547](https://github.com/starixs/StarDive/pull/547) Verify published model picks offline and reject duplicate scoring keys.<br>[#805](https://github.com/starixs/StarDive/pull/805) Skip malformed model entries without losing valid models or misreading tool support.<br>[#810](https://github.com/starixs/StarDive/pull/810) Clarify the default input behavior and fix the Windows offline setup command.<br>[#811](https://github.com/starixs/StarDive/pull/811) Retry replay index updates when a Windows reader briefly holds the file open.<br>[#813](https://github.com/starixs/StarDive/pull/813) Detect missing scenarios and incomplete click tests before exporting or comparing benchmarks. |
| [project-based-learning](https://github.com/practical-tutorials/project-based-learning)<br><sub>292,626 stars</sub> | [#875](https://github.com/practical-tutorials/project-based-learning/pull/875) Remove dead Scotch tutorials and update DigitalOcean links.<br>[#876](https://github.com/practical-tutorials/project-based-learning/pull/876) Update the Write You a Scheme repository link. |
| [awesome-web-security](https://github.com/qazbnm456/awesome-web-security)<br><sub>14,208 stars</sub> | [#182](https://github.com/qazbnm456/awesome-web-security/pull/182) Repair the GitHub Enterprise resource link.<br>[#183](https://github.com/qazbnm456/awesome-web-security/pull/183) Update the OWASP Juice Shop repository link. |
| [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)<br><sub>572,157 stars</sub> | [#1793](https://github.com/codecrafters-io/build-your-own-x/pull/1793) Updated six links to point directly to the new repositories. |
| [awesome-ai-engineering](https://github.com/dipakkr/awesome-ai-engineering)<br><sub>22,801 stars</sub> | [#1498](https://github.com/dipakkr/awesome-ai-engineering/pull/1498) Removed dead links and updated UCI, Weaviate and Hugging Face resources. |
| [free-programming-books](https://github.com/EbookFoundation/free-programming-books)<br><sub>404,584 stars</sub> | [#13292](https://github.com/EbookFoundation/free-programming-books/pull/13292) Updated links to interactive tutorials. |
| [awesome-react](https://github.com/enaqx/awesome-react)<br><sub>75,732 stars</sub> | [#1736](https://github.com/enaqx/awesome-react/pull/1736) Updated links to relocated repositories. |
| [first-contributions](https://github.com/firstcontributions/first-contributions)<br><sub>57,378 stars</sub> | [#118084](https://github.com/firstcontributions/first-contributions/pull/118084) Added my name to the contributor list as an onboarding exercise. |
| [lobsters](https://github.com/lobsters/lobsters)<br><sub>4,887 stars</sub> | [#2053](https://github.com/lobsters/lobsters/pull/2053) Kept short search terms tied to the title filter and added regression tests. |
| [logisim-evolution](https://github.com/logisim-evolution/logisim-evolution)<br><sub>8,091 stars</sub> | [#2629](https://github.com/logisim-evolution/logisim-evolution/pull/2629) Fixed clipped fields in decimal and floating-point pin editors. |
| [awesome-for-beginners](https://github.com/MunGell/awesome-for-beginners)<br><sub>93,010 stars</sub> | [#2034](https://github.com/MunGell/awesome-for-beginners/pull/2034) Removed two archived projects from the JSON source. |
| [pydantic-ai](https://github.com/pydantic/pydantic-ai)<br><sub>22,008 stars</sub> | [#5759](https://github.com/pydantic/pydantic-ai/pull/5759) Updated the Ragas link in the Pydantic Evals docs. |
| [awesome](https://github.com/sindresorhus/awesome)<br><sub>561,002 stars</sub> | [#4229](https://github.com/sindresorhus/awesome/pull/4229) Updated the AppImage list link. |
| [awesome-python](https://github.com/vinta/awesome-python)<br><sub>343,489 stars</sub> | [#3177](https://github.com/vinta/awesome-python/pull/3177) Updated repository links for Python tools. |
| [xllm](https://github.com/xLLM-AI/xllm)<br><sub>1,655 stars</sub> | [#1634](https://github.com/xLLM-AI/xllm/pull/1634) Fixed the license path in the Chinese README. |

</details>

<details>
<summary>23 open across 10 repositories</summary>

| Repository | Changes and PRs |
| --- | --- |
| [StarDive](https://github.com/starixs/StarDive)<br><sub>1,456 stars</sub> | [#545](https://github.com/starixs/StarDive/pull/545) Resume the same call after an automatic pause.<br>[#587](https://github.com/starixs/StarDive/pull/587) Clear stale results when model connection settings change.<br>[#807](https://github.com/starixs/StarDive/pull/807) Preserve gateway query parameters in model listings and chat requests.<br>[#822](https://github.com/starixs/StarDive/pull/822) Show the configured API host so remote Ollama servers are identified correctly.<br>[#823](https://github.com/starixs/StarDive/pull/823) Check that declining an insertion prevents it from running on each platform.<br>[#824](https://github.com/starixs/StarDive/pull/824) Validate timestamps in the model cache before listing or refreshing models.<br>[#827](https://github.com/starixs/StarDive/pull/827) Keep streaming replies when token counts are malformed and validate each count separately.<br>[#829](https://github.com/starixs/StarDive/pull/829) Read SQLite permission records directly in tests to avoid decoding errors on Chinese Windows.<br>[#832](https://github.com/starixs/StarDive/pull/832) Check that a queued click expires if the task or screen changes while waiting for speech.<br>[#835](https://github.com/starixs/StarDive/pull/835) Test denied log writes on Windows even without permission to create symbolic links.<br>[#836](https://github.com/starixs/StarDive/pull/836) Ignore empty text fragments when measuring time to first text in OpenAI Responses.<br>[#837](https://github.com/starixs/StarDive/pull/837) Distinguish free models from unknown prices and break ties in settings order.<br>[#838](https://github.com/starixs/StarDive/pull/838) Keep the latest error from each component when summarizing rotated Windows logs. |
| [awesome-courses](https://github.com/prakhar1989/awesome-courses)<br><sub>74,018 stars</sub> | [#387](https://github.com/prakhar1989/awesome-courses/pull/387) Correct the Cornell CS3152 course links.<br>[#388](https://github.com/prakhar1989/awesome-courses/pull/388) Update the canonical GitHub course links. |
| [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)<br><sub>572,157 stars</sub> | [#1792](https://github.com/codecrafters-io/build-your-own-x/pull/1792) Added a WebRTC tutorial. |
| [AgentRecall-X](https://github.com/Goldentrii/AgentRecall-X)<br><sub>380 stars</sub> | [#19](https://github.com/Goldentrii/AgentRecall-X/pull/19) Handled sync paths across operating systems. |
| [Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking)<br><sub>129,603 stars</sub> | [#218](https://github.com/Hack-with-Github/Awesome-Hacking/pull/218) Fixed contributor profile links. |
| [baoyan_teacher_search](https://github.com/kalinplus/baoyan_teacher_search)<br><sub>0 stars</sub> | [#1](https://github.com/kalinplus/baoyan_teacher_search/pull/1) Aligned Scholar retry timeouts with the tests. |
| [Awesome-LLM-Kernel-Agent](https://github.com/qhy991/Awesome-LLM-Kernel-Agent)<br><sub>40 stars</sub> | [#2](https://github.com/qhy991/Awesome-LLM-Kernel-Agent/pull/2) Corrected README badge and citation links. |
| [SmartPaste](https://github.com/thu-HZML/SmartPaste)<br><sub>6 stars</sub> | [#131](https://github.com/thu-HZML/SmartPaste/pull/131) Replaced a hardcoded local Live2D path. |
| [github-cheat-sheet](https://github.com/tiimgreen/github-cheat-sheet)<br><sub>61,300 stars</sub> | [#386](https://github.com/tiimgreen/github-cheat-sheet/pull/386) Updated the Git and GitHub Secrets talk link. |
| [345-ai-assistant](https://github.com/tingyunaiai9/345-ai-assistant)<br><sub>7 stars</sub> | [#1](https://github.com/tingyunaiai9/345-ai-assistant/pull/1) Read the SerpApi key from the environment. |

</details>

<!-- /profile:inventory -->

<!-- profile:summary -->

[All 60 public pull requests](./OPEN_SOURCE_RESUME.md) · <sub>Updated 30 Dec 2026</sub>

<!-- /profile:summary -->
