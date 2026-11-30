"""Small drawn scenes, one per pictured story.

Every scene is flat vector art in a 200 by 56 box (the page scales it to the
card). The top-left corner is left quiet for the story number and the top-right
for the label, so the subject sits in the middle and lower part of the box.
"""
import math


def _arc(cx, cy, r, start, end, colour, width):
    """A stroke along a half circle; angles in degrees from the left end."""
    def point(angle):
        rad = math.radians(angle)
        return cx - r * math.cos(rad), cy - r * math.sin(rad)
    x0, y0 = point(start)
    x1, y1 = point(end)
    return ('<path d="M%.1f %.1f A%s %s 0 0 1 %.1f %.1f" fill="none" stroke="%s" stroke-width="%s"/>'
            % (x0, y0, r, r, x1, y1, colour, width))


def _flag(x, y, w, h, bands, vertical=False):
    """A striped flag: bands is a list of (colour, share)."""
    out, offset = [], 0.0
    for colour, share in bands:
        if vertical:
            out.append('<rect x="%.1f" y="%s" width="%.1f" height="%s" fill="%s"/>' % (x + offset * w, y, share * w + 0.2, h, colour))
        else:
            out.append('<rect x="%s" y="%.1f" width="%s" height="%.1f" fill="%s"/>' % (x, y + offset * h, w, share * h + 0.2, colour))
        offset += share
    out.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="#3a3a3a" stroke-width=".5"/>' % (x, y, w, h))
    return "".join(out)


def _smoke(points, colour="#3d3a36"):
    return "".join('<circle cx="%s" cy="%s" r="%s" fill="%s" opacity=".88"/>' % (x, y, r, colour) for x, y, r in points)


def _flame(x, y, size=1.0):
    s = size
    return ('<path d="M%.1f %.1f q%.1f %.1f %.1f %.1f q%.1f %.1f %.1f %.1f q%.1f %.1f %.1f %.1f z" fill="#e8591a"/>'
            '<path d="M%.1f %.1f q%.1f %.1f %.1f %.1f q%.1f %.1f %.1f %.1f z" fill="#ffc93c"/>'
            % (x - 5 * s, y, -2 * s, -8 * s, 4 * s, -13 * s, 1 * s, 5 * s, 4 * s, 4 * s, 3 * s, 4 * s, 2 * s, 9 * s,
               x - 2 * s, y, 0, -5 * s, 2.5 * s, -8 * s, 2.5 * s, 4 * s, 2 * s, 8 * s))


def spain():
    """Congress of Deputies, a seat chart of the new chamber, the Spanish flag."""
    out = ['<rect width="200" height="56" fill="#cfe3f1"/><rect y="50" width="200" height="6" fill="#cbbf9f"/>']
    # the hemicycle: PSOE 116, others 48, PP with UPN 134, Vox 52 of 350
    shares, colours = [116, 48, 134, 52], ["#c8312b", "#8e8e8e", "#1d5fa8", "#5aa02c"]
    angle = 0.0
    for seats, colour in zip(shares, colours):
        span = 180.0 * seats / 350
        out.append(_arc(42, 50, 19, angle + 0.8, angle + span - 0.8, colour, 9))
        angle += span
    out.append('<text x="42" y="49.5" font-family="Georgia,serif" font-size="10.5" font-weight="700" text-anchor="middle" fill="#16130e">186</text>')
    # the building
    out.append('<polygon points="88,31 122,20 156,31" fill="#efe6cf" stroke="#9c8f6c" stroke-width=".8"/>')
    out.append('<rect x="90" y="31" width="64" height="3" fill="#d6caa6"/>')
    for x in (93, 103, 113, 127, 137, 147):
        out.append('<rect x="%d" y="34" width="4" height="13" fill="#fbf7ea" stroke="#9c8f6c" stroke-width=".5"/>' % x)
    out.append('<rect x="118.5" y="37" width="7" height="10" fill="#6b5a3a"/>')
    out.append('<rect x="86" y="47" width="72" height="2.5" fill="#bfb390"/><rect x="82" y="49.5" width="80" height="2.5" fill="#ab9f7c"/>')
    out.append('<rect x="171" y="24" width="1.2" height="27" fill="#4a4a4a"/>')
    out.append(_flag(172.2, 24.5, 17, 11, [("#c8102e", 0.25), ("#f6c200", 0.5), ("#c8102e", 0.25)]))
    return "".join(out)


def _mine(x, y):
    spikes = "".join('<line x1="%s" y1="%s" x2="%.1f" y2="%.1f" stroke="#141414" stroke-width="1.3"/>'
                     % (x, y, x + 6 * math.cos(math.radians(a)), y + 6 * math.sin(math.radians(a))) for a in range(0, 360, 45))
    return spikes + '<circle cx="%s" cy="%s" r="3.6" fill="#141414"/><circle cx="%s" cy="%s" r="1" fill="#d23a2a"/>' % (x, y, x, y)


def hormuz():
    """A tanker on fire in a narrow strait, two floating mines."""
    out = ['<rect width="200" height="56" fill="#f3dfb6"/>']
    out.append('<polygon points="0,27 24,21 52,24 80,19 112,23 150,18 200,22 200,28 0,28" fill="#c7a06a"/>')
    out.append('<rect y="27" width="200" height="29" fill="#2c6e9e"/>')
    out.append('<path d="M0 34h200M0 42h200M0 50h200" stroke="#4d8cb8" stroke-width=".8" stroke-dasharray="14 9"/>')
    out.append(_smoke([(92, 22, 6), (84, 15, 7), (74, 9, 8), (62, 5, 8)]))
    out.append('<polygon points="52,37 152,37 147,47 60,47" fill="#7a1f1f"/><rect x="52" y="35" width="100" height="3" fill="#1e1e1e"/>')
    out.append('<rect x="128" y="24" width="15" height="11" fill="#f2f2f2" stroke="#555" stroke-width=".5"/>')
    out.append('<rect x="133" y="18" width="5" height="6" fill="#1e1e1e"/>')
    out.append('<path d="M130 28h11M130 31h11" stroke="#2c6e9e" stroke-width="1"/>')
    for x in (66, 78, 108, 118):
        out.append('<rect x="%d" y="32" width="6" height="3" fill="#a8a8a8"/>' % x)
    out.append(_flame(96, 36, 1.15))
    out.append(_mine(26, 44) + _mine(176, 47))
    return "".join(out)


def frontline():
    """A front line on a map, Ukraine's flag, a pause sign for the offered truce."""
    out = ['<rect width="200" height="56" fill="#e3ead0"/>']
    out.append('<polygon points="118,0 200,0 200,56 96,56 104,44 98,32 112,20 108,8" fill="#ead7cc"/>')
    out.append('<path d="M118 0 L108 8 L112 20 L98 32 L104 44 L96 56" fill="none" stroke="#b3261e" stroke-width="2.4" stroke-dasharray="6 3.5"/>')
    out.append('<path d="M20 44c14-6 24 5 40-2s20-9 30-4" fill="none" stroke="#9db7c9" stroke-width="2"/>')
    for x, y in ((58, 30), (74, 46), (84, 22)):
        out.append('<rect x="%d" y="%d" width="5" height="5" fill="#8a8f7c"/>' % (x, y))
    out.append('<rect x="34" y="20" width="1.4" height="28" fill="#4a4a4a"/>')
    out.append(_flag(35.4, 20.5, 22, 14, [("#1f5bb5", 0.5), ("#f7d117", 0.5)]))
    out.append('<circle cx="150" cy="36" r="13" fill="#fffdf7" stroke="#16130e" stroke-width="1.6"/>')
    out.append('<rect x="143.5" y="28.5" width="4.6" height="15" fill="#16130e"/><rect x="151.9" y="28.5" width="4.6" height="15" fill="#16130e"/>')
    return "".join(out)


def swiss():
    """The Federal Palace under the Alps, the Swiss flag and a ballot box."""
    out = ['<rect width="200" height="56" fill="#d7e8f3"/>']
    out.append('<polygon points="0,46 26,22 44,38 70,16 96,40 124,20 150,42 176,26 200,44 200,50 0,50" fill="#9fb3c4"/>')
    out.append('<polygon points="26,22 32,28 21,28" fill="#fff"/><polygon points="70,16 77,23 63,23" fill="#fff"/>'
               '<polygon points="124,20 130,26 118,26" fill="#fff"/>')
    out.append('<rect y="48" width="200" height="8" fill="#9dbf8c"/>')
    out.append('<rect x="76" y="34" width="56" height="15" fill="#e2dac4" stroke="#9c8f6c" stroke-width=".6"/>')
    out.append('<path d="M92 34a12 12 0 0 1 24 0z" fill="#6f9c86" stroke="#4d7563" stroke-width=".6"/><rect x="102.5" y="19" width="3" height="4" fill="#4d7563"/>')
    for x in (80, 88, 96, 108, 116, 124):
        out.append('<rect x="%d" y="38" width="3" height="8" fill="#b9ad8e"/>' % x)
    out.append('<rect x="30" y="27" width="20" height="20" fill="#d52b1e"/><rect x="37.5" y="30.5" width="5" height="13" fill="#fff"/>'
               '<rect x="33.5" y="34.5" width="13" height="5" fill="#fff"/>')
    out.append('<rect x="148" y="36" width="30" height="16" fill="#27456b"/><rect x="155" y="35" width="16" height="2" fill="#16130e"/>')
    out.append('<polygon points="157,22 171,24 169,36 156,35" fill="#fffdf7" stroke="#777" stroke-width=".5"/>')
    out.append('<path d="M159.5 29l2.5 2.8 5-5.6" fill="none" stroke="#1e7a3c" stroke-width="1.8"/>')
    return "".join(out)


def _truck(x, y, body="#fdfdfd"):
    return ('<rect x="%s" y="%s" width="20" height="8" fill="%s" stroke="#666" stroke-width=".5"/>'
            '<rect x="%s" y="%s" width="7" height="6" fill="%s" stroke="#666" stroke-width=".5"/>'
            '<circle cx="%s" cy="%s" r="2.2" fill="#222"/><circle cx="%s" cy="%s" r="2.2" fill="#222"/><circle cx="%s" cy="%s" r="2.2" fill="#222"/>'
            % (x, y, body, x + 20, y + 2, body, x + 4, y + 8.6, x + 14, y + 8.6, x + 23.5, y + 8.6))


def gaza():
    """White vehicles of a foreign force at a crossing into a damaged city."""
    out = ['<rect width="200" height="56" fill="#ebe3cc"/><rect y="42" width="200" height="14" fill="#d6c49b"/>']
    for x, top, w in ((126, 22, 12), (140, 28, 10), (152, 18, 13), (167, 26, 11), (180, 22, 14)):
        out.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#9c988c"/>' % (x, top, w, 42 - top))
    out.append('<polygon points="152,18 158,18 155,24 160,26 152,26" fill="#ebe3cc"/><polygon points="180,22 187,22 184,27" fill="#ebe3cc"/>')
    out.append('<rect x="104" y="20" width="3" height="24" fill="#5b5b5b"/><rect x="104" y="22" width="20" height="2.4" fill="#c8312b"/>'
               '<rect x="109" y="22" width="5" height="2.4" fill="#fff"/><rect x="119" y="22" width="5" height="2.4" fill="#fff"/>')
    out.append('<path d="M0 46h200" stroke="#bda97c" stroke-width="1" stroke-dasharray="8 6"/>')
    out.append(_truck(28, 35) + _truck(62, 35))
    out.append('<path d="M92 30h9m-4-3.5l4 3.5-4 3.5" fill="none" stroke="#16130e" stroke-width="1.6"/>')
    return "".join(out)


def miners():
    """A coal mine mouth in bare hills, a headframe and two trucks."""
    out = ['<rect width="200" height="56" fill="#f1e3c3"/>']
    out.append('<polygon points="0,40 30,20 62,34 96,14 132,34 160,22 200,38 200,56 0,56" fill="#b78a57"/>')
    out.append('<polygon points="0,48 40,38 90,46 140,38 200,46 200,56 0,56" fill="#a07342"/>')
    out.append('<path d="M70 48v-9a9 9 0 0 1 18 0v9z" fill="#17120d"/><path d="M68 48v-9a11 11 0 0 1 22 0v9" fill="none" stroke="#6e5a40" stroke-width="2"/>')
    out.append('<path d="M72 51h44M76 49v4M84 49v4M92 49v4M100 49v4M108 49v4" stroke="#4b3f30" stroke-width="1"/>')
    out.append('<polygon points="98,45 112,45 110,50 100,50" fill="#3a3a3a"/><polygon points="99,45 102,41 108,41 111,45" fill="#17120d"/>')
    out.append('<path d="M124 48l6-22 6 22M127 37h6M125.5 43h9" fill="none" stroke="#4b3f30" stroke-width="1.5"/><circle cx="130" cy="26" r="2.4" fill="none" stroke="#4b3f30" stroke-width="1.3"/>')
    out.append(_truck(24, 40, "#d9d2c0") + _truck(150, 41, "#c9c0aa"))
    return "".join(out)


def sudan():
    """A drone over a Sahel road, a burnt car and a roadside restaurant."""
    out = ['<rect width="200" height="56" fill="#f4e4bf"/><rect y="40" width="200" height="16" fill="#d9b77a"/>']
    out.append('<path d="M0 49h200" stroke="#c19f63" stroke-width="5"/>')
    out.append('<rect x="34" y="28" width="2.4" height="14" fill="#5d4630"/><ellipse cx="35" cy="26" rx="14" ry="4.5" fill="#6f8f4e"/>')
    out.append('<g fill="#2b2b2b"><rect x="92" y="14" width="22" height="2.6" rx="1.3"/><rect x="100" y="8" width="3" height="15"/>'
               '<rect x="112" y="11.5" width="2" height="8"/></g>')
    out.append('<path d="M103 20l14 18" stroke="#b3261e" stroke-width="1" stroke-dasharray="3 2.5"/>')
    out.append(_smoke([(124, 30, 5), (130, 23, 6), (138, 16, 6.5)]))
    out.append('<rect x="108" y="40" width="24" height="6" fill="#33302b"/><polygon points="113,40 117,35 126,35 129,40" fill="#33302b"/>'
               '<circle cx="113.5" cy="46.5" r="2.6" fill="#111"/><circle cx="126.5" cy="46.5" r="2.6" fill="#111"/>')
    out.append(_flame(120, 38, 0.8))
    out.append('<rect x="156" y="30" width="30" height="14" fill="#e8dcc0" stroke="#8d7b55" stroke-width=".6"/>'
               '<polygon points="152,31 190,31 186,25 156,25" fill="#b5532f"/><rect x="161" y="35" width="7" height="9" fill="#6b5a3a"/>'
               '<rect x="173" y="34" width="9" height="5" fill="#9db7c9"/>')
    return "".join(out)


def capsule():
    """A crew capsule down on the steppe before dawn, its parachute beside it."""
    out = ['<rect width="200" height="56" fill="#1d2740"/><rect y="34" width="200" height="8" fill="#e39a55" opacity=".85"/>'
           '<rect y="30" width="200" height="5" fill="#8a5a6a" opacity=".6"/><rect y="41" width="200" height="15" fill="#6f5f3f"/>']
    for x, y in ((40, 8), (58, 16), (76, 6), (96, 22), (150, 26), (120, 27), (30, 24)):
        out.append('<circle cx="%d" cy="%d" r=".9" fill="#fff"/>' % (x, y))
    out.append('<path d="M62 20a22 13 0 0 1 44 0z" fill="#d23a2a"/><path d="M73 20a11 13 0 0 1 22 0z" fill="#fdfdfd"/>'
               '<path d="M62 20l20 22M106 20l-20 22M84 20v22" stroke="#d9d9d9" stroke-width=".6"/>')
    out.append('<polygon points="78,42 90,42 94,51 74,51" fill="#cfcfcf" stroke="#555" stroke-width=".6"/><rect x="73" y="50" width="22" height="2.6" fill="#3a2a22"/>'
               '<circle cx="84" cy="46.5" r="1.8" fill="#27456b"/>')
    out.append(_truck(124, 41, "#e9e9e9"))
    out.append('<rect x="160" y="33" width="1.2" height="16" fill="#ddd"/>' + _flag(161.2, 33.5, 13, 8.5, [("#de2910", 1.0)]))
    out.append('<circle cx="163.8" cy="36" r="1.2" fill="#ffde00"/>')
    return "".join(out)


def rocket():
    """A rocket lifting off its pad beside the sea."""
    out = ['<rect width="200" height="56" fill="#bcdcf1"/><rect y="45" width="200" height="5" fill="#5d9cc4"/><rect y="49" width="200" height="7" fill="#cbc4a8"/>']
    out.append('<path d="M62 50V12M70 50V12M62 14l8 6-8 6 8 6-8 6 8 6-8 6" fill="none" stroke="#5a5a5a" stroke-width="1"/>')
    out.append(_smoke([(76, 49, 7), (88, 51, 8), (102, 49, 7), (112, 52, 6), (66, 52, 6)], "#f4f4f4"))
    out.append('<polygon points="86,44 92,44 91,54 87,54" fill="#ffc93c"/><polygon points="85,44 93,44 89,50" fill="#e8591a"/>')
    out.append('<rect x="85.5" y="15" width="7" height="29" fill="#fdfdfd" stroke="#777" stroke-width=".5"/><rect x="85.5" y="26" width="7" height="2.4" fill="#222"/>')
    out.append('<path d="M84.5 15c0-5 2.5-9 4.5-10 2 1 4.500 5 4.5 10z" fill="#fdfdfd" stroke="#777" stroke-width=".5"/>')
    out.append('<polygon points="85.5,40 82,45 85.5,44" fill="#222"/><polygon points="92.500,40 96,45 92.500,44" fill="#222"/>')
    out.append('<circle cx="158" cy="33" r="6" fill="#fff" opacity=".9"/><circle cx="166" cy="35" r="5" fill="#fff" opacity=".9"/><circle cx="150" cy="35" r="4.500" fill="#fff" opacity=".9"/>')
    return "".join(out)


def tennis():
    """An indoor court, the silver cup and the Italian flag."""
    out = ['<rect width="200" height="56" fill="#1c2f52"/>']
    out.append('<polygon points="40,54 160,54 138,30 62,30" fill="#2f74bd"/>')
    out.append('<path d="M46 52h108l-18-20H64zM100 32v20M55 42h90" fill="none" stroke="#fff" stroke-width=".9"/>')
    out.append('<path d="M52 42h96" stroke="#fff" stroke-width="2.2"/><path d="M52 39v6M148 39v6" stroke="#ddd" stroke-width="1.2"/>')
    out.append('<path d="M20 20h20c0 9-4 14-10 14s-10-5-10-14z" fill="#d9dde3" stroke="#8a9099" stroke-width=".7"/>'
               '<path d="M20 22c-6 0-6 8 1 9M40 22c6 0 6 8-1 9" fill="none" stroke="#8a9099" stroke-width="1.2"/>'
               '<rect x="28" y="34" width="4" height="6" fill="#aab0b8"/><rect x="22" y="40" width="16" height="4" fill="#5b4a36"/>')
    out.append('<rect x="165" y="24" width="1.2" height="22" fill="#ddd"/>' + _flag(166.2, 24.5, 21, 13, [("#009246", 1 / 3), ("#fdfdfd", 1 / 3), ("#ce2b37", 1 / 3)], vertical=True))
    out.append('<circle cx="112" cy="37" r="2" fill="#d6e83a"/>')
    return "".join(out)


def grandprix():
    """A racing car under floodlights passing the chequered flag."""
    out = ['<rect width="200" height="56" fill="#141b33"/><rect y="40" width="200" height="16" fill="#4a4d55"/>']
    out.append('<path d="M0 40h200" stroke="#c8312b" stroke-width="2.4" stroke-dasharray="8 8"/><path d="M8 40h200" stroke="#fff" stroke-width="2.4" stroke-dasharray="8 8"/>')
    for x in (30, 70, 110):
        out.append('<rect x="%d" y="14" width="1.2" height="26" fill="#8a8f99"/><rect x="%d" y="11" width="9" height="3.6" fill="#fff6c9"/>' % (x, x - 4))
    out.append('<polygon points="52,47 60,42 84,41 92,37 104,37 108,41 126,43 132,47" fill="#19b3a6"/>'
               '<rect x="48" y="38.500" width="9" height="2.2" fill="#19b3a6"/><rect x="51" y="40" width="1.6" height="5" fill="#19b3a6"/>'
               '<rect x="124" y="45.5" width="12" height="2" fill="#dfe3e8"/><path d="M93 38.500h9l3 3h-14z" fill="#0d1220"/>')
    out.append('<circle cx="66" cy="47.500" r="4.6" fill="#0c0c0c"/><circle cx="116" cy="47.500" r="4.6" fill="#0c0c0c"/><circle cx="66" cy="47.500" r="1.6" fill="#f0c24a"/><circle cx="116" cy="47.500" r="1.6" fill="#f0c24a"/>')
    out.append('<rect x="156" y="22" width="1.4" height="24" fill="#ddd"/>')
    for row in range(3):
        for col in range(5):
            colour = "#fff" if (row + col) % 2 == 0 else "#111"
            out.append('<rect x="%.1f" y="%.1f" width="4.4" height="4.4" fill="%s"/>' % (157.4 + col * 4.4, 22.5 + row * 4.4, colour))
    return "".join(out)


def chess():
    """A chessboard with one king standing and one tipped over."""
    out = ['<rect width="200" height="56" fill="#2e241b"/>']
    for row in range(3):
        for col in range(11):
            colour = "#ecdcb6" if (row + col) % 2 == 0 else "#9a6a3c"
            out.append('<rect x="%d" y="%d" width="12" height="10" fill="%s"/>' % (34 + col * 12, 26 + row * 10, colour))
    king = ('<g transform="translate(%s %s) rotate(%s)"><rect x="-1.2" y="-27" width="2.4" height="8" fill="%s"/><rect x="-3.6" y="-24.6" width="7.2" height="2.4" fill="%s"/>'
            '<path d="M-5.500 -19h11l-2.500 13h-6z" fill="%s"/><rect x="-7.500" y="-6" width="15" height="4" rx="1" fill="%s"/><rect x="-6" y="-20.500" width="12" height="2.6" rx="1" fill="%s"/></g>')
    out.append(king % ((76, 48, 0) + ("#fbf6e6",) * 5))
    out.append(king % ((128, 49, 82) + ("#17130f",) * 5))
    out.append('<path d="M70 50h12M124 52h30" stroke="#000" stroke-width="1" opacity=".25"/>')
    return "".join(out)


def ecuador():
    """A snow-capped volcano above a city, a ballot box in Ecuador's colours."""
    out = ['<rect width="200" height="56" fill="#cfe6f5"/>']
    out.append('<polygon points="20,46 78,12 136,46" fill="#7d8c79"/><polygon points="78,12 64,20.500 71,23 78,19 85,24 92,20.500" fill="#fff"/>')
    out.append('<polygon points="110,46 150,26 196,46" fill="#93a48d"/>')
    out.append('<rect y="44" width="200" height="12" fill="#a9bf8d"/>')
    for x, top in ((36, 38), (44, 35), (52, 39), (60, 36), (96, 38), (104, 36), (112, 39)):
        out.append('<rect x="%d" y="%d" width="6" height="%d" fill="#e4dccb"/>' % (x, top, 46 - top))
    out.append(_flag(146, 34, 32, 18, [("#ffd100", 0.5), ("#0072ce", 0.25), ("#ef3340", 0.25)]))
    out.append('<rect x="153" y="33" width="18" height="2" fill="#16130e"/><polygon points="155,20 169,22 167,34 154,33" fill="#fffdf7" stroke="#777" stroke-width=".5"/>')
    out.append('<path d="M157.500 27l2.500 2.8 5-5.6" fill="none" stroke="#1e7a3c" stroke-width="1.8"/>')
    return "".join(out)


def rugby():
    """A stadium pitch, the H-shaped posts, a ball in flight and the French flag."""
    out = ['<rect width="200" height="56" fill="#22324a"/>']
    out.append('<path d="M0 20h200v4H0z" fill="#3d4f6b"/><path d="M0 24h200v3H0z" fill="#56688a"/>')
    for x in range(6, 200, 14):
        out.append('<circle cx="%d" cy="22" r="1.1" fill="#c9d3e3"/>' % x)
    out.append('<rect y="27" width="200" height="29" fill="#3f8f3a"/>')
    for x in range(0, 200, 25):
        out.append('<rect x="%d" y="27" width="12.500" height="29" fill="#47993f"/>' % x)
    out.append('<path d="M0 46h200" stroke="#fff" stroke-width=".9"/>')
    out.append('<path d="M86 50V12M108 50V12M86 36h22" stroke="#fdfdfd" stroke-width="1.8"/>')
    out.append('<ellipse cx="128" cy="18" rx="5" ry="3.200" transform="rotate(-25 128 18)" fill="#8a4b22" stroke="#fff" stroke-width=".5"/>')
    out.append('<path d="M118 26q-6 6-10 14" fill="none" stroke="#fff" stroke-width=".6" stroke-dasharray="1.500 1.500"/>')
    out.append('<rect x="160" y="10" width="1.2" height="26" fill="#ddd"/>' + _flag(161.2, 10.5, 24, 15, [("#0055a4", 1 / 3), ("#fdfdfd", 1 / 3), ("#ef4135", 1 / 3)], vertical=True))
    out.append('<rect x="12" y="31" width="44" height="13" rx="1.500" fill="#111"/>'
               '<text x="34" y="40.500" font-family="Helvetica,Arial" font-size="8" font-weight="700" fill="#f0c24a" text-anchor="middle">FRA 40–34</text>')
    return "".join(out)


def _suit(x, y):
    """A health worker in a white protective suit with a green apron, mask and visor."""
    return ('<rect x="%s" y="%s" width="9" height="15" rx="3" fill="#f4f6f7" stroke="#9aa5ab" stroke-width=".5"/>'
            '<circle cx="%s" cy="%s" r="3.600" fill="#f4f6f7" stroke="#9aa5ab" stroke-width=".5"/>'
            '<rect x="%s" y="%s" width="5" height="2.200" fill="#5ab0d8"/>'
            '<rect x="%s" y="%s" width="6" height="9" fill="#2e8b57"/>'
            % (x, y, x + 4.5, y - 3, x + 2, y - 4.2, x + 1.5, y + 3))


def ebola():
    """A field treatment centre: white tents with red crosses, two workers in protective suits."""
    out = ['<rect width="200" height="56" fill="#cfe3c8"/>']
    out.append('<rect y="42" width="200" height="14" fill="#b58a5a"/><path d="M0 18q30-8 60 0t70-2 70 3V30H0z" fill="#5f8f4a"/>')
    for x in (28, 78):
        out.append('<polygon points="%d,42 %d,24 %d,18 %d,24 %d,42" fill="#fbfbf8" stroke="#a7a79a" stroke-width=".6"/>'
                   % (x, x + 4, x + 20, x + 36, x + 40))
        out.append('<rect x="%d" y="27" width="10" height="3" fill="#d0201c"/><rect x="%d" y="23.500" width="3" height="10" fill="#d0201c"/>'
                   % (x + 15, x + 18.5))
        out.append('<rect x="%d" y="34" width="8" height="8" fill="#6a6a60"/>' % (x + 16))
    out.append('<path d="M126 42V22M126 22l-2 3" stroke="#444" stroke-width=".8"/>')
    out.append(_suit(140, 27) + _suit(156, 28))
    out.append('<rect x="174" y="34" width="16" height="8" fill="#e7c64a" stroke="#8a7330" stroke-width=".5"/>'
               '<path d="M176 36h12M176 39h12" stroke="#8a7330" stroke-width=".5"/>')
    return "".join(out)


def medal():
    """A bravery cross on its ribbon beside a beach."""
    out = ['<rect width="200" height="56" fill="#cfe6f5"/><rect y="34" width="200" height="10" fill="#4f9fc9"/><rect y="43" width="200" height="13" fill="#ead9aa"/>']
    out.append('<path d="M0 36q10-3 20 0t20 0 20 0 20 0" fill="none" stroke="#fff" stroke-width="1"/>')
    out.append('<rect x="92" y="10" width="14" height="16" fill="#8c1d2c"/><rect x="97" y="10" width="4" height="16" fill="#e7c15a"/>')
    out.append('<path d="M99 26l5 6h7v8h-7l-5 7-5-7h-7v-8h7z" fill="#e2b33c" stroke="#8f6a12" stroke-width=".8"/><circle cx="99" cy="36" r="3.6" fill="#8c1d2c"/>')
    return "".join(out)


def storm():
    """An airliner grounded under storm cloud."""
    out = ['<rect width="200" height="56" fill="#93a3b5"/><rect y="46" width="200" height="10" fill="#5d646e"/>']
    out.append(_smoke([(60, 14, 11), (78, 11, 13), (98, 14, 12), (116, 12, 11), (134, 15, 10)], "#4a5462"))
    out.append('<path d="M72 26l-5 9h5l-4 8M112 26l-5 9h5l-4 8" fill="none" stroke="#ffd84a" stroke-width="1.8"/>')
    out.append('<path d="M40 44h74c8 0 12-2 12-4s-4-4-12-4H52l-8-9h-5l3 9h-6z" fill="#fdfdfd" stroke="#666" stroke-width=".6"/><polygon points="76,40 92,40 80,50 72,50" fill="#d9dde3" stroke="#666" stroke-width=".5"/>')
    out.append('<path d="M0 50h200" stroke="#e8e8e8" stroke-width="1" stroke-dasharray="10 8"/>')
    return "".join(out)


def bridge():
    """A long river bridge with smoke rising at one end."""
    out = ['<rect width="200" height="56" fill="#e6ecd9"/><rect y="38" width="200" height="18" fill="#8fb4c9"/>']
    out.append('<path d="M0 30h200" stroke="#5f6670" stroke-width="3"/><path d="M0 24h200" stroke="#5f6670" stroke-width="1.4"/>')
    for x in range(4, 200, 12):
        out.append('<path d="M%d 30l6-6 6 6" fill="none" stroke="#5f6670" stroke-width="1"/>' % x)
    for x in (30, 78, 126, 174):
        out.append('<rect x="%d" y="31" width="5" height="16" fill="#9aa1ab"/>' % x)
    out.append(_smoke([(150, 20, 6), (158, 13, 7), (168, 7, 7)]))
    out.append(_flame(148, 29, 0.7))
    return "".join(out)


def ravine():
    """A bus gone over the edge of a mountain road."""
    out = ['<rect width="200" height="56" fill="#dfe8dc"/>']
    out.append('<polygon points="0,26 60,22 96,26 104,56 0,56" fill="#7f9a6c"/><polygon points="200,18 150,22 124,30 116,56 200,56" fill="#6f8a5f"/>')
    out.append('<polygon points="96,26 124,30 116,56 104,56" fill="#4a5a44"/>')
    out.append('<path d="M0 24l60-4 36 4" fill="none" stroke="#c9c2a8" stroke-width="5"/><path d="M0 24l60-4 36 4" fill="none" stroke="#fff" stroke-width=".8" stroke-dasharray="6 5"/>')
    out.append('<path d="M70 15v7M82 16v7M94 18v7" stroke="#b3261e" stroke-width="1.6"/><path d="M66 17l32 3" stroke="#b3261e" stroke-width="1.4"/>')
    out.append('<g transform="translate(110 40) rotate(62)"><rect x="-15" y="-6" width="30" height="12" rx="2" fill="#e0a82e" stroke="#7a5a12" stroke-width=".6"/>'
               '<rect x="-12" y="-4" width="5" height="4.500" fill="#cfe6f5"/><rect x="-5" y="-4" width="5" height="4.500" fill="#cfe6f5"/><rect x="2" y="-4" width="5" height="4.500" fill="#cfe6f5"/>'
               '<circle cx="-9" cy="6.500" r="2.6" fill="#1b1b1b"/><circle cx="9" cy="6.500" r="2.6" fill="#1b1b1b"/></g>')
    out.append('<path d="M100 26q6 6 8 12" fill="none" stroke="#16130e" stroke-width="1" stroke-dasharray="3 2.500"/>')
    out.append('<rect x="160" y="30" width="16" height="9" fill="#fdfdfd" stroke="#666" stroke-width=".5"/><rect x="166.500" y="31.500" width="3" height="6" fill="#d52b1e"/><rect x="165" y="33" width="6" height="3" fill="#d52b1e"/>'
               '<circle cx="163.500" cy="40" r="2" fill="#222"/><circle cx="172.500" cy="40" r="2" fill="#222"/>')
    return "".join(out)


def currency():
    """A falling exchange-rate line over banknotes."""
    out = ['<rect width="200" height="56" fill="#f2ecd9"/>']
    out.append('<path d="M24 12v36h120" fill="none" stroke="#8d8672" stroke-width="1"/>')
    for y in (20, 28, 36, 44):
        out.append('<path d="M24 %dh120" stroke="#d8d0b8" stroke-width=".6"/>' % y)
    out.append('<path d="M26 16l18 3 16 2 14 6 14 3 12 8 12 4 18 8" fill="none" stroke="#b3261e" stroke-width="2.6" stroke-linejoin="round"/>')
    out.append('<polygon points="140,50 134,43 143,42" fill="#b3261e"/>')
    out.append('<g transform="rotate(-8 168 38)"><rect x="150" y="28" width="38" height="19" fill="#b9d3b0" stroke="#4d7563" stroke-width=".8"/>'
               '<circle cx="169" cy="37.500" r="5.500" fill="none" stroke="#4d7563" stroke-width="1"/><rect x="153" y="31" width="5" height="3" fill="#4d7563"/><rect x="180" y="41" width="5" height="3" fill="#4d7563"/></g>')
    out.append('<g transform="rotate(6 160 44)"><rect x="142" y="36" width="36" height="17" fill="#d9c9a3" stroke="#8a6d2f" stroke-width=".8"/>'
               '<circle cx="160" cy="44.500" r="4.600" fill="none" stroke="#8a6d2f" stroke-width="1"/></g>')
    return "".join(out)


SCENES = {
    "ravine": ravine, "currency": currency,
    "spain": spain, "hormuz": hormuz, "frontline": frontline, "swiss": swiss, "gaza": gaza, "miners": miners,
    "sudan": sudan, "capsule": capsule, "rocket": rocket, "tennis": tennis, "grandprix": grandprix, "chess": chess,
    "rugby": rugby, "ebola": ebola, "ecuador": ecuador, "medal": medal, "storm": storm, "bridge": bridge,
}
