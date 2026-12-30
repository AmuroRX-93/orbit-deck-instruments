# Orbit Deck Instruments

Three independent cockpit display fonts with editable outlines and tabular digits. Choose **Panel** for a label you need to spot quickly, **Signal** for status text, and **Timer** for a changing readout. All three use the [SIL Open Font License 1.1](OFL.txt).

三款自绘驾驶舱字体，数字均为等宽。点击字体名即可下载 TTF。下方样张直接用仓库内的字体排印。另一个字族 [Orbit Deck Vector](https://github.com/AmuroRX-93/orbit-deck-vector) 单独维护。

| Font / 字体下载 | Example / 示例 | Use / 用途 | Source / 源码 |
|---|---|---|---|
| [Panel.ttf](https://github.com/AmuroRX-93/orbit-deck-instruments/raw/refs/heads/main/Panel.ttf) | `TARGET 04` | Bold equipment labels · 武装与目标标签 | [Panel.ttx](src/Panel.ttx) |
| [Signal.ttf](https://github.com/AmuroRX-93/orbit-deck-instruments/raw/refs/heads/main/Signal.ttf) | `NO SIGNAL` | Monitor status · 监视器状态 | [Signal.ttx](src/Signal.ttx) |
| [Timer.ttf](https://github.com/AmuroRX-93/orbit-deck-instruments/raw/refs/heads/main/Timer.ttf) | `53:21.00` | Slanted seven-segment display · 七段计时与读数 | [Timer.ttx](src/Timer.ttx) |

## Panel

![Panel in a target display with its capitals and digits](specimens/Panel.png)

## Signal

![Signal with two camera numbers, its capitals and digits](specimens/Signal.png)

## Timer

![Timer with elapsed time, digits, punctuation and seven-segment letters](specimens/Timer.png)

## Coverage / 字符范围

- **Panel & Signal** each support 100 code points. Printable ASCII, a non-breaking space, degree sign, en dash, em dash and minus sign. Lowercase input displays as capitals.
- **Timer** supports 40 code points. Digits, `:+-.,/%°`, space, non-breaking space, and `ABCDEFLHUP` in either case. B and D have seven-segment b and d forms. The small captions around the time display in the specimen use Signal.
- Panel 和 Signal 的英文小写显示为大写。Timer 仅供数字、符号和少量字母使用。样张中的计时器周边注释由 Signal 排印。三个字族均不含汉字，中文混排请指定回退字体。
- These are independently drawn interpretations of science-fiction display lettering. 本项目为独立绘制的科幻仪表字形，未提取官方字体。

## Build and verify / 重建与校验

Edit the TTX sources in `src/` to change the outlines or spacing. From the project root, use Python 3.10 and fontTools 4.55.3 for a byte-identical rebuild. Pillow is only needed for the specimen sheets.

在仓库根目录运行以下命令。默认模式在内存中重建并核对三个 TTF。修改源码后可指定新输出目录，脚本会保留已有文件。

```sh
python3 -m pip install fonttools==4.55.3 Pillow
python3 proof.py
python3 proof.py --out build/fonts --specimens build/sheets
```

## License / 许可

Copyright 2026 The Orbit Deck Instruments Project Authors. [SIL Open Font License 1.1](OFL.txt). No Reserved Font Names.
