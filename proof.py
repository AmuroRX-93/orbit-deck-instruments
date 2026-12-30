"""Build Orbit Deck Instruments from editable TTX sources in the repository root."""
from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
from pathlib import Path

from fontTools.ttLib import TTFont


def build(name):
    font = TTFont(recalcTimestamp=False)
    font.importXML(f"src/{name}.ttx")
    stream = BytesIO()
    font.save(stream)
    data = stream.getvalue()
    checked = TTFont(BytesIO(data), checkChecksums=2)
    for tag in checked.keys():
        checked[tag]
    cmap = checked.getBestCmap()
    expected = (set(" 0123456789:+-.,/%°ABCDEFLHUPabcdeflhup") if name == "Timer"
                else set(map(chr, range(32, 127))) | set("°–—−"))
    assert set(map(ord, expected | {"\u00a0"})) == set(cmap)
    assert len({checked["hmtx"][cmap[i]][0] for i in range(48, 58)}) == 1
    assert checked["OS/2"].fsType == 0
    assert checked["name"].getDebugName(14) == "https://openfontlicense.org"
    print(f"{name}  {len(cmap)} code points  {sha256(data).hexdigest()}")
    return data


def specimen(fonts, name, path):
    from PIL import Image, ImageDraw, ImageFont
    accent, base, label, hero = {
        "Panel": ("#ffa082", "#1c1119", "TARGET IDENTIFICATION", "FUNNEL BIT"),
        "Signal": ("#79e7ea", "#071b25", "MONITOR STATUS", "NO SIGNAL"),
        "Timer": ("#f8acd9", "#17132b", "ELAPSED TIME", "53:21.00"),
    }[name]
    image = Image.new("RGB", (1600, 848), base)
    g = ImageDraw.Draw(image)
    white, dim = "#eff3ff", "#99a9c6"
    line = tuple((a * 4 + b) // 5 for a, b in zip(bytes.fromhex(base[1:]), bytes.fromhex(accent[1:])))

    def text(x, y, s, size, color=white, anchor="ls", face=name):
        font = ImageFont.truetype(BytesIO(fonts[face]), size)
        l, t, r, b = g.textbbox((x, y), s, font=font, anchor=anchor)
        assert l >= 0 and r <= image.width and t >= 0 and b <= image.height, (s, l, t, r, b)
        g.text((x, y), s, font=font, fill=color, anchor=anchor)

    def caption(x, y, s, ink=dim, align="ls"):
        text(x, y, s, 22, ink, align, "Signal")

    text(74, 79, "ORBIT DECK  /  " + name.upper(), 30, white, face="Signal")
    caption(1526, 77, label, accent, "rs")
    for y in (124, 486, 748):
        g.line((74, y, 1526, y), fill=line, width=2)
    if name == "Panel":
        for x, sx in ((115, 1), (1485, -1)):
            for y, sy in ((188, 1), (421, -1)):
                g.line((x+52*sx,y,x,y,x,y+37*sy),fill=accent,width=6)
        text(800, 326, hero, 118, accent, "ms")
        text(800, 394, "TARGET  04     /     UNKNOWN", 27, white, "ms")
    elif name == "Signal":
        for x, num in [(258, "04"), (1342, "08")]:
            for rad in (86, 99):
                g.arc((x-rad, 303-rad, x+rad, 303+rad), 36, 326, fill=line, width=3)
            text(x, 327, num, 68, accent, "ms")
            text(x, 445, "CAM", 26, dim, "ms")
        text(800, 337, hero, 94, accent, "ms")
    else:
        for i in range(61):
            x = 80 + i*24
            g.line((x, 171, x, 171+(26 if i%5==0 else 10)), fill=accent if i%5==0 else line, width=3)
        text(800, 408, hero, 255, accent, "ms")
    rows = ([("DIGITS", "0123456789   03:51.45", 80),
             ("SYMBOLS", "+ - . , / % °   A B C D E F L H U P", 59)] if name == "Timer" else
            [("CAPITALS", "ABCDEFGHIJKLMNOPQRSTUVWXYZ", 40 if name == "Panel" else 45),
             ("FIGURES", "0123456789    +  -  /  %  :  °", 53)])
    for (description, letters, size), y in zip(rows, (593, 686)):
        caption(74, y-6, description)
        text(365, y, letters, size)
    caption(74, 810, "TABULAR FIGURES", accent)
    caption(1526, 810, "1.000    /    SIL OFL 1.1", dim, "rs")
    with path.open("xb") as stream:
        image.save(stream, format="PNG")


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, help="Write new TTF files instead of checking the included files")
    p.add_argument("--specimens", type=Path, help="Render all specimen PNGs into this folder")
    args = p.parse_args()
    fonts = {name: build(name) for name in ("Panel", "Signal", "Timer")}
    for name, data in fonts.items():
        filename = name + ".ttf"
        if args.out:
            args.out.mkdir(exist_ok=True, parents=True)
            with (args.out / filename).open("xb") as stream:
                stream.write(data)
        elif data != Path(filename).read_bytes():
            raise SystemExit(f"{filename} differs from the rebuilt font. Check source and fontTools version.")
    if args.specimens:
        args.specimens.mkdir(exist_ok=True, parents=True)
        for name in fonts:
            specimen(fonts, name, args.specimens / (name + ".png"))


if __name__ == "__main__":
    main()
