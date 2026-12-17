# One Image: A Friendly Robot Trying to Bake Bread

[![u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![Rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/gdd-sys/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![Reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/gdd-sys/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Bounty: https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef

Entry (`main.py` copies `entry.png` to `/output/entry.png` and verifies it with sha256):

A tiny earnest round kitchen robot, dusted in flour with flour handprints on its cheeks and a crooked chef hat, balances on one foot on a wooden stool while proudly hoisting a hilariously lopsided, steaming sourdough loaf bigger than itself — warm 3D animated-film concept style, built around one clear comic idea: the proud little baker and the loaf that nearly wins.

How it was produced: generated with an AI image model from a text prompt describing exactly that scene (tiny flour-dusted robot, one-foot balance on a stool, oversized leaning sourdough, warm simple kitchen, no text), then converted to a square 1024x1024 PNG and palette-quantized to 256 colors so it fits the 1 MiB gate (499,219 bytes). `main.py` (standard library only) checks the PNG signature, exact 1024x1024 dimensions, size limit and chunk CRCs, copies it to `/output/entry.png`, and reads the copy back to verify it matches byte-for-byte via sha256.

Run: `python3 -P -s main.py`
