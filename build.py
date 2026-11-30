#!/usr/bin/env python3
"""Draw entry.png: the world's news of Sunday 29 November 2026 on one page.

Run on a desk machine (needs Google Chrome and Pillow); main.py, the entry
program, only copies the PNG this writes.

    python3 build.py            # write entry.png
    python3 build.py --check    # also list any text that does not fit its box
"""
import html
import os
import subprocess
import sys
import tempfile

import scenes
import stories
import worldmap

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
SIZE = 1024

TIER_COLOUR = {"OFFICIAL": "#0f5c7a", "CONFIRMED": "#1e7a3c", "REPORTED": "#b46a00", "CLAIM": "#7b3fa0"}

# page grid, in pixels from the top
LEAD_TOP, LEAD_H = 168, 156
GRID_TOP, CARD_W, CARD_H, CARD_GAP = 328, 248, 140, 4
ALSO_TOP, ALSO_ROWS, ALSO_ROW_H = 758, 12, 15.8

CSS = """
:root{--ink:#16130e;--paper:#f5f0e3;--card:#fffdf7;--rule:#c9bd9c;--red:#a01d1d;--gold:#f0c24a;--grey:#665f50}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1024px;height:1024px;overflow:hidden}
body{background:var(--paper);color:var(--ink);font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;position:relative;
 -webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}
.sec{position:absolute;left:10px;width:1004px;overflow:hidden}
#top{position:absolute;left:0;top:0;width:1024px;height:20px;background:var(--ink);color:#fff;font-weight:700;font-size:11px;
 line-height:20px;padding:0 10px;letter-spacing:.7px;white-space:nowrap;overflow:hidden}
#top .r{float:right;color:var(--gold);letter-spacing:.4px}
#date{top:19px;height:55px;font-family:Georgia,"Times New Roman",serif;font-weight:700;font-size:50px;line-height:55px;
 text-align:center;letter-spacing:-.5px;white-space:nowrap}
#deck{top:72px;height:19px;font-family:Georgia,serif;font-style:italic;font-size:15px;line-height:19px;color:var(--red);
 text-align:center;white-space:nowrap}
#stats{top:93px;height:34px;border-top:2px solid var(--ink);border-bottom:1px solid var(--ink);display:flex}
.st{flex:1 1 0;display:flex;align-items:center;gap:6px;padding:0 7px;border-left:1px solid var(--rule);overflow:hidden}
.st:first-child{border-left:0;padding-left:2px}
.st b{font-family:Georgia,serif;font-size:22px;line-height:30px;color:var(--red);white-space:nowrap;flex:none}
.st span{font-size:9.6px;line-height:11px;font-weight:600}
#regs{top:130px;height:14px;display:flex;gap:2px}
.rg{flex:1 1 auto;color:#fff;font-size:8.4px;font-weight:700;line-height:14px;text-align:center;white-space:nowrap;
 letter-spacing:.3px;padding:0 2px}
#time{top:147px;height:18px;background:var(--ink);color:#fff;font-size:10.2px;line-height:18px;padding:0 7px;display:flex;
 justify-content:space-between;white-space:nowrap}
#time b{color:var(--gold)}
.card{position:absolute;background:var(--card);border:1px solid var(--rule);overflow:hidden}
.card svg{display:block}
.num{position:absolute;left:4px;top:4px;width:19px;height:19px;border-radius:50%%;background:var(--ink);color:#fff;
 font-size:10.5px;font-weight:700;line-height:17px;text-align:center;border:1px solid #fff}
.card>.tier{position:absolute;left:26px;top:6px;font-size:8.4px;line-height:14px;padding:0 5px;border:1px solid #fff}
.tag{position:absolute;right:0;top:4px;background:var(--ink);color:#fff;font-size:12.4px;font-weight:800;
 line-height:18px;padding:0 6px;letter-spacing:.3px;white-space:nowrap}
.pic50{position:relative;height:50px}
.txt{padding:3px 7px 0}
.kick{height:12px;font-size:8.6px;font-weight:700;letter-spacing:.4px;text-transform:uppercase;white-space:nowrap;
 overflow:hidden;line-height:12px}
.h{font-family:Georgia,serif;font-weight:700;font-size:15.4px;line-height:16.4px;margin-top:1px;height:32.8px;overflow:hidden;
 letter-spacing:-.15px}
.b{font-size:10.6px;line-height:12.6px;margin-top:2px}
.b b,.why b{color:var(--red)}
.s{font-size:8.6px;line-height:11px;color:var(--grey);margin-top:2px;white-space:nowrap;overflow:hidden}
.tier{color:#fff;font-size:7.6px;font-weight:700;line-height:11px;padding:0 4px;border-radius:2px;letter-spacing:.4px;
 text-transform:uppercase}
#lead{left:10px;top:%(lead_top)dpx;width:690px;height:%(lead_h)dpx;display:flex}
#lead .pic{width:262px;flex:none;border-right:1px solid var(--rule);background:#f9f4e6}
#lead .seat{padding:3px 7px 0;font-size:8.6px;font-weight:700;letter-spacing:.4px;color:var(--grey);white-space:nowrap}
#lead .tag{background:var(--red);font-size:11px;line-height:18px;padding:0 7px}
#lead .txt{padding:5px 10px 0;flex:1 1 auto}
#lead .h{font-size:26px;line-height:27.5px;height:auto;margin-top:3px}
#lead .b{font-size:11.6px;line-height:14.2px;margin-top:4px}
.why{font-size:11px;line-height:13.6px;margin-top:4px}
.why b{font-size:9px;letter-spacing:.5px}
#lead .s{font-size:9px;margin-top:4px}
.bar{position:relative;display:flex;height:17px;margin:3px 7px 0;font-size:8.4px;letter-spacing:-.1px;font-weight:700;color:#fff;line-height:17px;white-space:nowrap}
.bar span{overflow:hidden;text-align:center}
.maj{position:absolute;top:15px;height:7px;width:0;border-left:2px dashed var(--ink)}
.majl{padding:3px 7px 0;font-size:9.2px;line-height:12px}
.majl b{color:var(--red)}
#map{position:absolute;left:704px;top:%(lead_top)dpx;width:310px;height:%(lead_h)dpx;background:var(--card);border:1px solid var(--rule);
 padding:4px 6px 0;overflow:hidden}
#map .t{font-size:10px;font-weight:700;color:var(--red);letter-spacing:.6px;line-height:13px;white-space:nowrap}
#map .t span{color:var(--grey);font-weight:400;letter-spacing:0;font-size:8.8px}
#map svg{display:block;margin:2px auto 0;border:1px solid var(--rule)}
.leg{display:flex;flex-wrap:wrap;column-gap:6px;font-size:8.6px;line-height:10.6px;margin-top:3px}
.leg div{white-space:nowrap}
.leg b{color:var(--red);margin-right:2px}
#alsoh{top:%(also_top)dpx;height:16px;border-top:2px solid var(--ink);font-size:10.6px;font-weight:700;color:var(--red);
 letter-spacing:.6px;line-height:15px;white-space:nowrap}
#alsoh span{color:var(--grey);font-weight:400;letter-spacing:0;margin-left:8px}
.col{position:absolute;top:%(col_top)dpx;overflow:hidden}
.a{height:%(row_h)spx;line-height:%(row_h)spx;font-size:11.4px;white-space:nowrap;overflow:hidden;letter-spacing:-.1px}
.a i{font-style:normal;color:var(--red);font-weight:700;font-size:10.6px;display:inline-block;width:18px;vertical-align:top}
.a em,.a b{vertical-align:top}
.a .tier{display:inline-block;vertical-align:1px;line-height:10px;font-size:7px;padding:0 3px;margin:0 2px}
.a em{font-style:normal;color:var(--grey);font-size:8.8px;margin-left:3px}
#dc{top:%(dc_top)dpx;height:38px;border:1.5px solid var(--red);background:var(--card);padding:1px 8px;font-size:10.3px;
 line-height:17px}
#dc .lab{background:var(--red);color:#fff;font-weight:700;font-size:10px;padding:1.5px 6px;letter-spacing:.8px;margin-right:6px}
#key{top:1004px;height:18px;font-size:9.4px;line-height:18px;white-space:nowrap;display:flex;justify-content:space-between}
#key .tier{display:inline-block;line-height:12px;font-size:8px;margin-right:4px;vertical-align:1px}
#key span.g{color:var(--grey)}
#key span.i{margin-right:11px}
""" % {"lead_top": LEAD_TOP, "lead_h": LEAD_H, "also_top": ALSO_TOP, "col_top": ALSO_TOP + 17,
       "row_h": ALSO_ROW_H, "dc_top": ALSO_TOP + 17 + int(ALSO_ROWS * ALSO_ROW_H) + 2}

FIT_JS = """
window.onload=function(){var bad=[];document.querySelectorAll('.fit').forEach(function(e){
if(e.scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1){bad.push((e.id||e.className)+' | '+
e.textContent.replace(/\\s+/g,' ').slice(0,60)+' | w '+e.scrollWidth+'>'+e.clientWidth+' h '+e.scrollHeight+'>'+e.clientHeight)}});
var p=document.createElement('pre');p.id='ovf';p.style.display='none';p.textContent='FITCOUNT '+bad.length+'\\n'+bad.join('\\n');
document.body.appendChild(p)}
"""


def esc(text):
    return html.escape(str(text), quote=False)


def rich(text):
    """Escape text; a leading 'lead-in|' part is set bold in red."""
    if "|" in text:
        lead, rest = text.split("|", 1)
        return "<b>%s</b> %s" % (esc(lead), esc(rest))
    return esc(text)


def tier(name):
    return '<span class="tier" style="background:%s">%s</span>' % (TIER_COLOUR[name], name)


def region_colour(region):
    return stories.REGIONS[region][1]


def kicker(story):
    label = "%s · %s · %s" % (stories.REGIONS[story["region"]][0], story["place"], story["field"])
    return '<div class="kick fit" style="color:%s">%s</div>' % (region_colour(story["region"]), esc(label))


def scene_svg(name, width, height):
    inner = scenes.SCENES[name]()
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 200 56" '
            'preserveAspectRatio="xMidYMid slice">%s</svg>' % (width, height, inner))


def seat_bar(parts, majority):
    total = sum(count for _, count, _ in parts)
    cells = "".join('<span style="background:%s;width:%.2f%%">%s</span>' % (colour, 100.0 * count / total, esc(label))
                    for label, count, colour in parts)
    return '<div class="bar">%s<div class="maj" style="left:%.2f%%"></div></div>' % (cells, 100.0 * majority / total)


def lead_card(story):
    parts = ['<div id="lead" class="card">']
    parts.append('<div class="pic">%s' % scene_svg(story["scene"], 262, 80))
    parts.append('<div class="seat">CONGRESS OF DEPUTIES · 350 SEATS</div>')
    parts.append(seat_bar(story["bar"], 176))
    parts.append('<div class="majl fit">Black tick: the <b>176</b> seats needed for a majority. '
                 'PP, UPN and Vox together hold <b>186</b>.</div></div>')
    parts.append('<div class="num">1</div>%s' % tier(story["tier"]))
    parts.append('<div class="txt fit">%s<div class="h">%s</div>' % (kicker(story), esc(story["head"])))
    parts.append('<div class="b">%s</div>' % rich(story["body"]))
    parts.append('<div class="why"><b>WHY IT MATTERS</b> %s</div>' % esc(story["why"]))
    parts.append('<div class="s">%s</div></div></div>' % esc(story["src"]))
    return "".join(parts)


def small_card(story, number, left, top):
    parts = ['<div class="card fit" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx">' % (left, top, CARD_W, CARD_H)]
    parts.append('<div class="pic50">%s<div class="tag">%s</div></div>' % (scene_svg(story["scene"], CARD_W - 2, 50), esc(story["tag"])))
    parts.append('<div class="num">%d</div>%s' % (number, tier(story["tier"])))
    parts.append('<div class="txt">%s<div class="h fit">%s</div>' % (kicker(story), esc(story["head"])))
    parts.append('<div class="b">%s</div>' % rich(story["body"]))
    parts.append('<div class="s fit">%s</div></div></div>' % esc(story["src"]))
    return "".join(parts)


def also_row(number, item):
    mark = tier(item["tier"]) if item["tier"] in ("REPORTED", "CLAIM") else ""
    return '<div class="a fit"><i>%d</i><b>%s:</b> %s%s<em>%s</em></div>' % (
        number, esc(item["place"]), esc(item["text"]), mark, esc(item["src"]))


def region_strip(all_stories):
    counts = {}
    for story in all_stories:
        counts[story["region"]] = counts.get(story["region"], 0) + 1
    cells = []
    for key in stories.REGION_ORDER:
        if key in counts:
            name, colour = stories.REGIONS[key]
            cells.append('<div class="rg" style="background:%s">%s %d</div>' % (colour, esc(name), counts[key]))
    return "".join(cells), len(counts)


def map_panel(pictured, listed):
    pins = []
    for number, story in enumerate(pictured, 1):
        lon, lat, dx, dy = story["pin"]
        pins.append((number, lon, lat, dx, dy, region_colour(story["region"])))
    width, height = 248, 95
    dots = []
    for item in listed:
        if item.get("at"):
            x, y = worldmap.project(item["at"][0], item["at"][1], width, height)
            dots.append('<circle cx="%s" cy="%s" r="1.8" fill="#a01d1d" stroke="#fff" stroke-width="0.5"/>' % (x, y))
    picture = worldmap.svg(width, height, pins)
    # the dots go under the pins: put them before the first pin mark
    first_pin = min(i for i in (picture.find('<line'), picture.find('<circle')) if i >= 0)
    picture = picture[:first_pin] + "".join(dots) + picture[first_pin:]
    legend = "".join("<div><b>%d</b>%s</div>" % (number, esc(story["pinname"])) for number, story in enumerate(pictured, 1))
    return ('<div id="map" class="fit"><div class="t">WHERE IT HAPPENED <span>pins = picture numbers · red dots = list below</span></div>%s'
            '<div class="leg">%s</div></div>' % (picture, legend))


def page(check=False):
    lead, cards, also = stories.LEAD, stories.CARDS, stories.ALSO
    pictured = [lead] + cards
    everything = pictured + also
    strip, region_count = region_strip(everything)
    field_count = len({story["field"] for story in everything})
    out = ["<!doctype html><html><head><meta charset='utf-8'><style>%s</style></head><body>" % CSS]
    out.append('<div id="top" class="fit">THE WORLD IN ONE DAY<span class="r">%d STORIES · %d REGIONS · %d FIELDS · %d DRAWN SCENES · '
               'ALL HAPPENED OR FIRST REPORTED ON SUN 29 NOV 2026</span></div>'
               % (len(everything), region_count, field_count, len(pictured)))
    out.append('<div id="date" class="sec fit">%s</div>' % esc(stories.DATE_LINE))
    out.append('<div id="deck" class="sec fit">%s</div>' % esc(stories.DECK))
    out.append('<div id="stats" class="sec">%s</div>' % "".join(
        '<div class="st fit"><b>%s</b><span>%s</span></div>' % (esc(big), esc(label)) for big, label in stories.STATS))
    out.append('<div id="regs" class="sec fit">%s</div>' % strip)
    out.append('<div id="time" class="sec fit"><b>SUNDAY IN UTC</b>%s</div>' % "".join(
        "<span><b>%s</b> %s</span>" % (esc(when), esc(what)) for when, what in stories.TIMELINE))
    out.append(lead_card(lead))
    out.append(map_panel(pictured, also))
    for index, story in enumerate(cards):
        row, column = divmod(index, 4)
        out.append(small_card(story, index + 2, 10 + column * (CARD_W + CARD_GAP), GRID_TOP + row * (CARD_H + CARD_GAP)))
    out.append('<div id="alsoh" class="sec fit">ALSO ON SUNDAY 29 NOVEMBER<span>%d more stories from that day, each with its source</span></div>'
               % len(also))
    for column in range(3):
        rows = also[column * ALSO_ROWS:(column + 1) * ALSO_ROWS]
        body = "".join(also_row(len(pictured) + column * ALSO_ROWS + offset + 1, item) for offset, item in enumerate(rows))
        out.append('<div class="col" style="left:%dpx;width:330px">%s</div>' % (10 + column * 337, body))
    out.append('<div id="dc" class="sec fit"><span class="lab">DATE CHECK</span>%s</div>' % stories.DATE_CHECK)
    out.append('<div id="key" class="sec fit"><span>%s</span><span class="g">%s</span></div>' % (
        "".join('<span class="i">%s%s</span>' % (tier(name), esc(meaning)) for name, meaning in stories.TIER_KEY),
        esc(stories.FOOT)))
    if check:
        out.append("<script>%s</script>" % FIT_JS)
    out.append("</body></html>")
    return "".join(out)


def chrome(args):
    command = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
               "--window-size=%d,%d" % (SIZE, SIZE + 200)] + args
    return subprocess.run(command, capture_output=True, text=True, timeout=120)


def main():
    check = "--check" in sys.argv
    with tempfile.TemporaryDirectory() as work:
        source = os.path.join(work, "page.html")
        with open(source, "w", encoding="utf-8") as handle:
            handle.write(page(check=False))
        shot = os.path.join(work, "shot.png")
        result = chrome(["--screenshot=" + shot, "file://" + source])
        if not os.path.exists(shot):
            sys.exit("build.py: Chrome wrote no screenshot\n" + result.stderr[-2000:])
        from PIL import Image
        image = Image.open(shot).convert("RGB").crop((0, 0, SIZE, SIZE))
        target = os.path.join(HERE, "entry.png")
        image.save(target, "PNG", optimize=True)
        print("wrote %s: %dx%d, %d bytes" % (target, image.width, image.height, os.path.getsize(target)))
        if check:
            with open(source, "w", encoding="utf-8") as handle:
                handle.write(page(check=True))
            dom = chrome(["--virtual-time-budget=3000", "--dump-dom", "file://" + source]).stdout
            start = dom.find('<pre id="ovf"')
            report = dom[start:dom.find("</pre>", start)] if start >= 0 else "no fit report found"
            print(html.unescape(report.split(">", 1)[-1]))


if __name__ == "__main__":
    main()
