<p align="center">
  <img src="./assets/tianyu-night.png" width="100%" alt="Tianyu Hu — a shooting star over the river and a voice waveform on a laptop">
</p>

<p align="center">
  <strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a> · <a href="#engineering">Engineering</a> · <a href="./OPEN_SOURCE_RESUME.md">PR archive</a>
</p>

<table>
  <tr>
    <td align="center" width="320"><strong><a href="https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic+is%3Amerged&amp;type=pullrequests">24</a></strong><br><sub>Merged PRs</sub></td>
    <td align="center" width="320"><strong>15</strong><br><sub>Repositories</sub></td>
    <td align="center" width="320"><strong>★ 2.47M</strong><br><sub>Upstream stars</sub></td>
  </tr>
</table>

I’m **Tianyu Hu** (胡天禹). I work on voice input and model evaluation for [StarDive](https://github.com/starixs/StarDive). I’ve also fixed bugs in [Lobsters](https://github.com/lobsters/lobsters/pull/2053) search and the [Logisim-evolution](https://github.com/logisim-evolution/logisim-evolution/pull/2629) circuit simulator.

## Selected contributions

<table>
  <tr><th align="left" width="450">Developer resources</th><th align="center" width="210">Stars</th><th align="center" width="300">Merged PRs</th></tr>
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

## Engineering

### [StarDive](https://github.com/starixs/StarDive) · [8 merged PRs](https://github.com/starixs/StarDive/pulls?q=is%3Apr+author%3Alonelyhty+is%3Amerged)

**Windows voice input**　`JavaScript`

Cancelling a recording while Windows was asking for microphone access left the text box locked. I fixed both [dictation](https://github.com/starixs/StarDive/pull/320) and [live calls](https://github.com/starixs/StarDive/pull/387). You can type immediately, and a late permission response can’t interrupt the next call.

**Model evaluation**　`Python`

In my test case, a duplicate `"ok"` field turned a failure into a pass. I made the [benchmark comparison](https://github.com/starixs/StarDive/pull/328) reject duplicate keys and verified that **288 comparisons** of valid reports gave the same results as before. I also added a [regression check](https://github.com/starixs/StarDive/pull/547) for the published model recommendations.

### [Lobsters](https://github.com/lobsters/lobsters/pull/2053) · Ruby

I fixed how the search parser handles `title:xz`. It keeps the title filter and explains the minimum length without issuing an invalid query. All **109 RSpec examples** in the parser and search suites passed.

### [Logisim-evolution](https://github.com/logisim-evolution/logisim-evolution/pull/2629) · Java Swing

I adjusted the layout and padding in the decimal and floating-point pin editors so Windows display scaling no longer clips the input field.

## Pull requests

[44 public PRs](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic&type=pullrequests) across 28 repositories · [14 open](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic+is%3Aopen&type=pullrequests) · [6 closed without merge](https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic+is%3Aclosed+is%3Aunmerged&type=pullrequests)

<details>
<summary><strong>Merged · 24 PRs in 15 repositories</strong></summary>

| Repository · Stars / Forks | Changes and PRs |
| --- | --- |
| [StarDive](https://github.com/starixs/StarDive)<br><sub>913 / 126</sub> | Voice cancellation, shortcut conflicts, gateway URLs, error messages and benchmark checks. [#320](https://github.com/starixs/StarDive/pull/320) [#387](https://github.com/starixs/StarDive/pull/387) [#487](https://github.com/starixs/StarDive/pull/487) [#541](https://github.com/starixs/StarDive/pull/541) [#539](https://github.com/starixs/StarDive/pull/539) [#543](https://github.com/starixs/StarDive/pull/543) [#328](https://github.com/starixs/StarDive/pull/328) [#547](https://github.com/starixs/StarDive/pull/547) |
| [lobsters](https://github.com/lobsters/lobsters)<br><sub>4,883 / 1,002</sub> | Kept short search terms tied to the title filter and added regression tests. [#2053](https://github.com/lobsters/lobsters/pull/2053) |
| [logisim-evolution](https://github.com/logisim-evolution/logisim-evolution)<br><sub>8,076 / 1,111</sub> | Fixed clipped fields in decimal and floating-point pin editors. [#2629](https://github.com/logisim-evolution/logisim-evolution/pull/2629) |
| [pydantic-ai](https://github.com/pydantic/pydantic-ai)<br><sub>21,952 / 3,605</sub> | Updated the Ragas link in the Pydantic Evals docs. [#5759](https://github.com/pydantic/pydantic-ai/pull/5759) |
| [xllm](https://github.com/xLLM-AI/xllm)<br><sub>1,652 / 357</sub> | Fixed the license path in the Chinese README. [#1634](https://github.com/xLLM-AI/xllm/pull/1634) |
| [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)<br><sub>571,207 / 53,215</sub> | Updated six links to point directly to the new repositories. [#1793](https://github.com/codecrafters-io/build-your-own-x/pull/1793) |
| [awesome](https://github.com/sindresorhus/awesome)<br><sub>558,857 / 39,313</sub> | Updated the AppImage list link. [#4229](https://github.com/sindresorhus/awesome/pull/4229) |
| [free-programming-books](https://github.com/EbookFoundation/free-programming-books)<br><sub>404,370 / 67,424</sub> | Updated links to interactive tutorials. [#13292](https://github.com/EbookFoundation/free-programming-books/pull/13292) |
| [awesome-python](https://github.com/vinta/awesome-python)<br><sub>342,569 / 29,278</sub> | Updated repository links for Python tools. [#3177](https://github.com/vinta/awesome-python/pull/3177) |
| [project-based-learning](https://github.com/practical-tutorials/project-based-learning)<br><sub>292,365 / 36,973</sub> | Removed dead tutorials and updated DigitalOcean and Write You a Scheme links. [#875](https://github.com/practical-tutorials/project-based-learning/pull/875) [#876](https://github.com/practical-tutorials/project-based-learning/pull/876) |
| [awesome-for-beginners](https://github.com/MunGell/awesome-for-beginners)<br><sub>92,879 / 8,113</sub> | Removed two archived projects from the JSON source. [#2034](https://github.com/MunGell/awesome-for-beginners/pull/2034) |
| [awesome-react](https://github.com/enaqx/awesome-react)<br><sub>75,695 / 7,710</sub> | Updated links to relocated repositories. [#1736](https://github.com/enaqx/awesome-react/pull/1736) |
| [awesome-ai-engineering](https://github.com/dipakkr/awesome-ai-engineering)<br><sub>22,773 / 4,929</sub> | Removed dead links and updated UCI, Weaviate and Hugging Face resources. [#1498](https://github.com/dipakkr/awesome-ai-engineering/pull/1498) |
| [awesome-web-security](https://github.com/qazbnm456/awesome-web-security)<br><sub>14,198 / 1,901</sub> | Fixed the GitHub Enterprise and OWASP Juice Shop links. [#182](https://github.com/qazbnm456/awesome-web-security/pull/182) [#183](https://github.com/qazbnm456/awesome-web-security/pull/183) |
| [first-contributions](https://github.com/firstcontributions/first-contributions)<br><sub>57,338 / 114,637</sub> | Added my name to the contributor list as an onboarding exercise. [#118084](https://github.com/firstcontributions/first-contributions/pull/118084) |

</details>

<details>
<summary><strong>Open · 14 PRs in 10 repositories</strong></summary>

| Repository · Stars / Forks | Changes and PRs |
| --- | --- |
| [StarDive](https://github.com/starixs/StarDive)<br><sub>913 / 126</sub> | Model selection, mode sync, resuming a paused call and connection checks. [#322](https://github.com/starixs/StarDive/pull/322) [#391](https://github.com/starixs/StarDive/pull/391) [#545](https://github.com/starixs/StarDive/pull/545) [#587](https://github.com/starixs/StarDive/pull/587) |
| [SmartPaste](https://github.com/thu-HZML/SmartPaste)<br><sub>6 / 2</sub> | Replaced a hardcoded local Live2D path. [#131](https://github.com/thu-HZML/SmartPaste/pull/131) |
| [baoyan_teacher_search](https://github.com/kalinplus/baoyan_teacher_search)<br><sub>0 / 1</sub> | Aligned Scholar retry timeouts with the tests. [#1](https://github.com/kalinplus/baoyan_teacher_search/pull/1) |
| [345-ai-assistant](https://github.com/tingyunaiai9/345-ai-assistant)<br><sub>7 / 1</sub> | Read the SerpApi key from the environment. [#1](https://github.com/tingyunaiai9/345-ai-assistant/pull/1) |
| [AgentRecall-X](https://github.com/Goldentrii/AgentRecall-X)<br><sub>380 / 60</sub> | Handled sync paths across operating systems. [#19](https://github.com/Goldentrii/AgentRecall-X/pull/19) |
| [Awesome-LLM-Kernel-Agent](https://github.com/qhy991/Awesome-LLM-Kernel-Agent)<br><sub>39 / 3</sub> | Corrected README badge and citation links. [#2](https://github.com/qhy991/Awesome-LLM-Kernel-Agent/pull/2) |
| [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)<br><sub>571,207 / 53,215</sub> | Added a WebRTC tutorial. [#1792](https://github.com/codecrafters-io/build-your-own-x/pull/1792) |
| [Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking)<br><sub>129,235 / 11,232</sub> | Fixed contributor profile links. [#218](https://github.com/Hack-with-Github/Awesome-Hacking/pull/218) |
| [awesome-courses](https://github.com/prakhar1989/awesome-courses)<br><sub>73,928 / 8,467</sub> | Updated Cornell CS3152 and GitHub course links. [#387](https://github.com/prakhar1989/awesome-courses/pull/387) [#388](https://github.com/prakhar1989/awesome-courses/pull/388) |
| [github-cheat-sheet](https://github.com/tiimgreen/github-cheat-sheet)<br><sub>61,214 / 5,490</sub> | Updated the Git and GitHub Secrets talk link. [#386](https://github.com/tiimgreen/github-cheat-sheet/pull/386) |

</details>

<sub>27 Dec 2026 · The 15 repositories that merged my PRs have 2,469,727 stars combined. Including open PRs brings the total to 2,734,536 stars across 23 distinct repositories.</sub>
