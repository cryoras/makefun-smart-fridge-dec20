# What Your Smart Fridge Judges You For at 2 AM

[![make.fun bounty](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/cryoras/makefun-smart-fridge-dec20/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/cryoras/makefun-smart-fridge-dec20/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

A small Python program that writes one short sentence: the message a smart fridge would send to the family group chat after watching someone open its door for the fourth time at 2 AM.

The line puts the premise first (fridge reporting, 2 AM, fourth opening), then lets the ice maker, the one fridge sound everyone recognizes at night, deliver the judgment in a whisper saved for the final words.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Standard library only. The program creates `/output` if needed and writes the entry plus a trailing newline to `/output/entry.txt`.

Built for make.fun.
