# Lock the Look: One Character, Every Shot

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/muherilobak-web/lock-the-character/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/muherilobak-web/lock-the-character/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A reusable formula for short animated AI videos that keeps one original character recognizable across scenes, shots, expressions, and poses — with a constant voice. It covers building a master character sheet with fixed identity anchors, a trigger word and exact palette, locking generation with a base seed plus logged per-shot seeds, reference strength or a LoRA, re-anchoring to the master sheet against chaining drift, a copy-paste shot template with a filled example, licensed-voice and lip-sync discipline, and a QC pass with reject criteria and concrete fixes for face, outfit, hands, lip-sync, and voice drift.

Run `main.py`; it writes the formula as UTF-8 text to `entry.txt` inside an `output` folder under `MAKEFUN_OUTPUT_DIR` (or the filesystem root when that variable is unset).
