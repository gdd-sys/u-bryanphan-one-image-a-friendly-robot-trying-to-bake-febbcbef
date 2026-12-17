# One Image: A Friendly Robot Trying to Bake Bread

[![u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![Rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/gdd-sys/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![Reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/gdd-sys/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Bounty: https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef

Entry (`main.py` copies `entry.png` to `/output/entry.png` and verifies it with sha256):

A tiny earnest round kitchen robot, dusted in flour with flour handprints and glowing cheeks on its glossy face screen and a squashed chef hat, balances on one foot on a wooden stool while proudly hoisting like a trophy a hilariously lopsided, steaming sourdough loaf bigger than itself — one side ballooned huge and golden, the other collapsed and drooping sideways, flour bursting into warm window light. Warm 3D animated-film concept style, built around one clear comic idea: the proud little baker and the loaf that nearly wins.

How it was produced: regenerated with an AI image model from a text prompt describing exactly that scene (tiny flour-dusted robot with big sparkling eyes, one-foot balance on a stool, oversized sourdough with one ballooned side and one collapsed drooping side, warm uncluttered kitchen, no text), then converted to a square 1024x1024 PNG and palette-quantized to 256 colors with libimagequant so it fits the 1 MiB gate while keeping its saturated teal eyes and golden crust (580,951 bytes, sha256 `8d39da0bb8f0b5f1841783475c0149a6a7eed6d711a9b51a1f8fe3c0ee4104ec`). `main.py` (standard library only) checks the PNG signature, exact 1024x1024 dimensions, size limit, chunk CRCs and the pinned sha256, copies it to `/output/entry.png`, and reads the copy back to verify it matches byte-for-byte via sha256.

Run: `python3 -P -s main.py`
