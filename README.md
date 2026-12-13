# TwinClick · Same button, different words

**[Replay the clicks ↗](https://tryu-ai.github.io/twinclick/#en)** · [中文体验](https://tryu-ai.github.io/twinclick/#zh)

**An offline, bilingual replay of 672 first-press predictions by Dexter-1 0.8B.** No desktop access, native input, remote inference, signup or analytics in the replay. Change the wording or UI in a paired comparison and inspect every hit and miss.

[中文说明](README.zh.md) · [Single-file viewer](index.html) · [Raw traces](results/) · [Reproduction](METHOD.md)

![Two predictions on one bilingual screen](preview.png)

### A small interaction that mattered on these screens

A Chinese instruction names one of two visible lines on the **same bilingual button**. On four new layouts, quoting the Chinese line hit **30/48**. Quoting its English subtitle hit **43/48**. Of the 48 paired positions, 16 improved, three regressed, 27 hit both ways and two missed both ways. The four screens had gains of 6, 2, 4 and 1 hits respectively.

The qualifier matters. When the screen had Chinese labels only, substituting an English translation hit just **12/48** on the earlier four layouts. Adding a subtitle while continuing to quote Chinese also did not help on average. A blanket rule to translate instructions is unsupported.

### Explore

Download the raw [index.html](index.html) file and open it. Use `#en` or `#zh` to fix the initial language. The first screen is the held-out comparison. Click a square, use left and right arrows or choose **Next contrast**. **All conditions and method** lets you pair any two comparable conditions. Playbacks use actual predicted coordinates. The timing is illustrative.

| Phase | Layouts | Runs | Observation |
|---|---:|---:|---|
| [Cross screen and cue language](protocol.md) | 4 | 192 | English screen 48/48 with either cue. Chinese screen 33/48 with English framing and 35/48 with Chinese framing. Cues quote visible labels. |
| [UI changes](replication.md) | 4 new | 240 | Chinese 31, larger Chinese 33, bilingual naming Chinese 30, English gloss in the prompt 31, English screen 48. Each out of 48. |
| [Exploratory wording probe](probe.md) | same four | 96 | English subtitle named on bilingual UI 45/48. English label absent on Chinese UI 12/48. |
| [Fresh-layout check](holdout.md) | 4 new | 144 | Chinese-only 32, bilingual naming Chinese 30, bilingual naming English 43. Each out of 48. |

### Scope

One [English-tagged checkpoint](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B), one local MLX implementation, 12 purpose-built layouts and 32 static screenshots. This is a simplified simulation of suggested first button-down positions. It excludes real desktop input, network and client scheduling, hover changes, later actions, task completion and any human timing comparison. Multiple conditions reuse the same positions. There are **144 distinct target positions**. The 672 predictions are not 672 independent interfaces. Our figures cannot stand in for general language ability, arbitrary websites, other models or the developer's [own evaluation](https://steelmanlabs.com/blog/dexter-1-08b).

### Use or extend it

Re-score with `python3 src/score.py` and rebuild with `python3 src/build.py`. Both use the standard library. [Run locally](METHOD.md) to test the same scenes or supply a compatible trace file. If reproducing with another model, keep the stimuli paired, include non-clicks, and report the first proposed press separately from end-to-end task success. Never attach screenshots containing personal or proprietary information.

Independent work. No affiliation with or endorsement by Steelman Labs. All screens are invented for the test. No model weights or third-party implementation is bundled. [License](LICENSE) · [Notice](NOTICE).

## Feedback

Seen a different pattern? A useful report has one synthetic screen, the target and two exact prompts. Avoid private screenshots or account details. [Project issues](https://github.com/tryu-ai/twinclick/issues)
