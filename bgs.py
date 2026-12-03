import random, math, base64, json

# Line-art food icons drawn in a 48x48 box. Stroke color is applied by the group.
I = {
"lotus": '<path d="M24 38c-6-4-9-10-9-17 4 2 7 5 9 9 2-4 5-7 9-9 0 7-3 13-9 17z"/><path d="M24 30c-2-6-2-12 0-18 2 6 2 12 0 18z"/><path d="M6 32c6 0 12 2 18 6 6-4 12-6 18-6"/>',
"stones": '<ellipse cx="24" cy="38" rx="15" ry="5"/><ellipse cx="24" cy="28" rx="11" ry="4.5"/><ellipse cx="24" cy="19" rx="7.5" ry="3.5"/><path d="M24 15c0-5 3-8 7-9-1 4-3 7-7 9z"/>',
"drop": '<path d="M24 6C18 16 13 23 13 29a11 11 0 0 0 22 0c0-6-5-13-11-23z"/><path d="M19 30a5 5 0 0 0 5 5"/>',
"candle": '<rect x="17" y="20" width="14" height="22" rx="2"/><path d="M24 20v-4"/><path d="M24 7c-3 3-4 5-4 7a4 4 0 0 0 8 0c0-2-1-4-4-7z"/>',
"taco": '<path d="M5 34a19 19 0 0 1 38 0z"/><path d="M9 27q3-5 6 0q3-5 6 0q3-5 6 0q3-5 6 0q3-5 6 0"/><circle cx="17" cy="22" r="1.6"/><circle cx="29" cy="21" r="1.6"/>',
"chile": '<path d="M15 12q3 7 8 9q13 6 17 21q-13-3-21-13q-5-7-4-17z"/><path d="M15 12q-1-5 4-7"/>',
"lime": '<circle cx="24" cy="24" r="15"/><circle cx="24" cy="24" r="11"/><path d="M24 13v22M13 24h22M16 16l16 16M32 16L16 32"/>',
"avocado": '<path d="M24 6c6 0 9 8 11 14c4 11-2 21-11 21s-15-10-11-21c2-6 5-14 11-14z"/><circle cx="24" cy="29" r="6"/>',
"shrimp": '<path d="M36 12c-12-4-24 4-24 16c0 7 5 12 11 12"/><path d="M36 12c2 8-3 16-11 18"/><path d="M20 17l4 5M16 23l5 3M15 30l6 1"/><path d="M23 40l-5 4M23 40l2 5"/><path d="M36 12l6-4M36 12l7 0"/>',
"fish": '<path d="M6 24c6-9 18-11 28-4c-10 7-22 5-28-4z" transform="translate(0 4)"/><path d="M34 24l9-7v14z"/><circle cx="14" cy="26" r="1.6"/>',
"wave": '<path d="M3 22q5-7 10 0t10 0t10 0t10 0"/><path d="M3 32q5-7 10 0t10 0t10 0t10 0"/>',
"crepe": '<path d="M7 36h34L24 9z"/><path d="M24 9l-6 27"/><path d="M12 30q6 3 12 0t12 0"/>',
"whisk": '<path d="M24 44V28"/><path d="M24 28c-9-6-9-22 0-24c9 2 9 18 0 24z"/><path d="M24 28c-4-6-4-20 0-24c4 4 4 18 0 24z"/>',
"strawberry": '<path d="M24 42c-10-6-15-14-14-21c1-5 7-6 14-6s13 1 14 6c1 7-4 15-14 21z"/><path d="M17 15l7-7l7 7M24 8v7"/><circle cx="19" cy="23" r=".9"/><circle cx="28" cy="22" r=".9"/><circle cx="24" cy="30" r=".9"/><circle cx="18" cy="31" r=".9"/><circle cx="30" cy="30" r=".9"/>',
"coffee": '<path d="M9 20h24v10a10 10 0 0 1-10 10h-4a10 10 0 0 1-10-10z"/><path d="M33 23h3a5 5 0 0 1 0 10h-4"/><path d="M16 14q-2-3 0-6M22 14q-2-3 0-6M28 14q-2-3 0-6"/>',
"croissant": '<path d="M5 30c4-12 14-18 19-18s15 6 19 18c-6-3-10-2-12 2c-2-6-12-6-14 0c-2-4-6-5-12-2z"/><path d="M17 15l3 14M31 15l-3 14M24 12v17"/>',
"wine": '<path d="M15 6h18c0 12-3 18-9 18s-9-6-9-18z"/><path d="M24 24v14M16 42h16"/><path d="M16 13h16"/>',
"pasta": '<path d="M12 6v12a4 4 0 0 0 8 0V6M16 6v10M16 22v20"/><path d="M28 30c0-5 4-8 8-8s8 3 8 8-4 9-8 9-8-4-8-9z" transform="translate(-4 0)"/><path d="M27 30q5-4 10 0q-4 5-8 2" />',
"olive": '<path d="M6 40C16 30 26 20 42 8"/><ellipse cx="16" cy="26" rx="6" ry="2.5" transform="rotate(-40 16 26)"/><ellipse cx="26" cy="22" rx="6" ry="2.5" transform="rotate(30 26 22)"/><ellipse cx="30" cy="12" rx="6" ry="2.5" transform="rotate(-50 30 12)"/><ellipse cx="13" cy="37" rx="3.4" ry="4.6"/>',
"lemon": '<path d="M8 24c0-9 8-14 16-14s16 5 16 14-8 14-16 14S8 33 8 24z"/><path d="M8 24l-4-1M40 24l4-1"/><path d="M15 20q9-5 18 0"/>',
"steak": '<path d="M10 16c6-8 22-8 28 2c4 8-2 18-12 20c-10 2-20-4-18-12c1-4 4-5 2-10z"/><circle cx="31" cy="22" r="4"/><path d="M15 28q6 2 12-2"/>',
"flame": '<path d="M24 44c-9 0-14-7-13-15c1-7 7-10 7-19c6 4 9 9 9 14c2-2 3-5 3-8c5 5 8 10 8 15c0 7-5 13-14 13z"/><path d="M24 44c-4 0-6-3-6-7c0-4 4-6 5-10c3 3 7 6 7 10s-2 7-6 7z"/>',
"burger": '<path d="M8 22c0-8 7-13 16-13s16 5 16 13z"/><path d="M6 27q3-3 6 0t6 0t6 0t6 0t6 0t6 0"/><rect x="8" y="30" width="32" height="5" rx="2.5"/><path d="M9 38h30a4 4 0 0 1-4 4H13a4 4 0 0 1-4-4z"/><circle cx="18" cy="15" r=".9"/><circle cx="26" cy="13" r=".9"/><circle cx="31" cy="17" r=".9"/>',
"fries": '<path d="M12 22h24l-4 20H16z"/><path d="M16 22l-2-14M21 22l-1-17M26 22l1-16M31 22l3-13"/><path d="M15 30q9 4 18 0"/>',
"bowl": '<path d="M6 24h36a18 16 0 0 1-36 0z"/><path d="M18 42h12"/><path d="M28 20l14-16M33 20l12-13"/><path d="M14 24q2-6 7-4q3-5 8 0"/>',
"dumpling": '<path d="M6 32c0-10 8-18 18-18s18 8 18 18z"/><path d="M14 20l2 5M20 16l1 6M28 16l-1 6M34 20l-2 5"/><path d="M6 32q18 6 36 0"/>',
"sushi": '<circle cx="24" cy="24" r="16"/><circle cx="24" cy="24" r="11"/><path d="M20 22q4-5 8 0q-2 5-8 0z"/><circle cx="25" cy="28" r="2"/>',
"lantern": '<path d="M24 4v5M18 9h12M18 39h12M24 39v5"/><path d="M18 9c-12 6-12 24 0 30h12c12-6 12-24 0-30z"/><path d="M24 9v30M17 13c-5 6-5 16 0 22M31 13c5 6 5 16 0 22"/>',
"martini": '<path d="M8 8h32L24 26z"/><path d="M24 26v14M16 42h16"/><path d="M30 14l6-8"/><circle cx="27" cy="15" r="2.6"/>',
"margarita": '<path d="M6 12h36c0 7-8 11-18 11S6 19 6 12z"/><path d="M24 23v4c-5 0-7 3-7 5h14c0-2-2-5-7-5"/><path d="M24 32v8M16 42h16"/><path d="M36 12l6-7l2 7"/><path d="M6 12h36" stroke-dasharray="1 3"/>',
"beer": '<path d="M10 16h22v24a4 4 0 0 1-4 4H14a4 4 0 0 1-4-4z"/><path d="M32 20h4a4 4 0 0 1 4 4v8a4 4 0 0 1-4 4h-4"/><path d="M10 16c-2-6 4-10 8-7c2-4 8-4 10 0c4-2 8 2 4 7"/><path d="M16 22v16M22 22v16M27 22v16"/>',
"palm": '<path d="M24 44c0-12 0-20-2-28"/><path d="M22 16C16 8 8 8 4 12c6-1 11 1 15 5"/><path d="M22 16c4-9 12-11 18-8c-6 1-11 3-15 9"/><path d="M22 16c-8-1-14 4-15 10c4-4 9-6 14-6"/><path d="M22 16c8-2 15 2 17 8c-4-3-9-5-15-4"/>',
"agave": '<path d="M24 42V12M24 42L10 14M24 42L38 14M24 42L4 26M24 42L44 26"/><path d="M8 42h32"/>',
"sun": '<circle cx="24" cy="24" r="8"/><path d="M24 4v7M24 37v7M4 24h7M37 24h7M10 10l5 5M33 33l5 5M38 10l-5 5M15 33l-5 5"/>',
"egg": '<path d="M10 22c-4 10 6 18 16 16c10-1 16-8 12-16c-3-6-8-4-12-9c-5-5-13 1-16 9z"/><circle cx="24" cy="25" r="6"/>',
"concha": '<path d="M6 34c0-12 8-20 18-20s18 8 18 20z"/><path d="M6 34h36"/><path d="M24 14v20M15 18l6 16M33 18l-6 16M9 25l11 9M39 25l-11 9"/>',
"leaf": '<path d="M8 40C8 20 20 8 40 8c0 20-12 32-32 32z"/><path d="M8 40L32 16M18 30h8M24 24v-8"/>',
"book": '<path d="M24 12c-6-4-14-4-18-2v28c4-2 12-2 18 2c6-4 14-4 18-2V10c-4-2-12-2-18 2z"/><path d="M24 12v28"/><path d="M10 17h9M10 22h9M29 17h9M29 22h9"/>',
"tumbler": '<path d="M10 14h28l-3 26a3 3 0 0 1-3 3H16a3 3 0 0 1-3-3z"/><path d="M11 24h26"/><rect x="16" y="27" width="8" height="8" rx="1.5"/><rect x="25" y="29" width="7" height="7" rx="1.5" transform="rotate(12 28 32)"/>',
"sparkle": '<path d="M24 6c2 10 8 16 18 18c-10 2-16 8-18 18c-2-10-8-16-18-18c10-2 16-8 18-18z"/>',
"paella": '<circle cx="24" cy="26" r="15"/><path d="M4 26h5M39 26h5"/><path d="M16 22q3-4 6 0M26 20q3-4 6 0M18 32q3-4 6 0M28 30q3-4 6 0"/><path d="M14 27l3 1M25 26l2 2M31 24l1 3"/>',
"flower": '<circle cx="24" cy="24" r="4"/><circle cx="24" cy="13" r="6"/><circle cx="24" cy="35" r="6"/><circle cx="13" cy="24" r="6"/><circle cx="35" cy="24" r="6"/>',
"pineapple": '<ellipse cx="24" cy="31" rx="11" ry="13"/><path d="M15 24l18 14M33 24L15 38M14 32l10-9M34 32l-10-9"/><path d="M24 18c-2-6-6-10-10-12c5 0 8 3 10 6c1-4 4-8 8-10c-3 4-4 9-4 14"/>',
"icecream": '<path d="M14 22l10 22l10-22"/><path d="M12 22c-2-8 4-14 12-14s14 6 12 14z"/><path d="M18 30l8-6M20 36l8-7"/>',
"champagne": '<path d="M19 4h10c1 12-1 20-5 20s-6-8-5-20z"/><path d="M24 24v16M17 42h14"/><circle cx="34" cy="10" r="1.6"/><circle cx="38" cy="18" r="1.2"/><circle cx="33" cy="22" r="1"/>',
"pizza": '<path d="M24 44L6 10c12-6 24-6 36 0z"/><path d="M8 14c10-5 22-5 32 0"/><circle cx="20" cy="20" r="3"/><circle cx="28" cy="26" r="3"/><circle cx="23" cy="33" r="2.5"/>',
"coconut": '<circle cx="22" cy="30" r="14"/><path d="M12 24c6 3 14 3 20 0"/><path d="M28 18l10-14l4 2"/><path d="M32 4q4 0 6 4"/>',
"grill": '<path d="M8 20h32a16 14 0 0 1-32 0z"/><path d="M8 20h32M14 34l-4 10M34 34l4 10"/><path d="M13 14l4-4M21 14l4-4M29 14l4-4"/>',
"music": '<path d="M18 36V10l20-4v26"/><circle cx="13" cy="36" r="5"/><circle cx="33" cy="32" r="5"/><path d="M18 16l20-4"/>',
"anchor": '<circle cx="24" cy="9" r="4"/><path d="M24 13v30M14 20h20M8 30c0 8 8 13 16 13s16-5 16-13M8 30l-3 3M8 30l4 2M40 30l3 3M40 30l-4 2"/>',
"corn": '<path d="M24 6c6 0 9 8 9 18s-3 18-9 18-9-8-9-18 3-18 9-18z"/><path d="M19 14h10M17 21h14M17 28h14M19 35h10M24 6v36"/><path d="M15 26c-6 4-8 10-6 16 4-2 8-6 10-10M33 26c6 4 8 10 6 16-4-2-8-6-10-10"/>',
"golf": '<path d="M16 42V6l18 7-18 7"/><ellipse cx="22" cy="42" rx="12" ry="3"/><circle cx="34" cy="36" r="3"/>',
"carrot": '<path d="M30 18L8 42l2-14 20-10z" transform="translate(2 -2)"/><path d="M32 16c2-6 6-8 10-8c-2 4-4 6-8 8c4-1 7 0 9 3c-4 1-7 0-9-3"/>',
}

def icon(name, x, y, s, rot, color, op, sw=2.2):
    k = s / 48
    return (f'<use href="#i-{name}" transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f}) scale({k:.2f}) translate(-24 -24)" '
            f'stroke="{color}" stroke-width="{sw/k*0.9:.1f}" opacity="{op}"/>')

W, H = 800, 240

def papel(colors, y=0):
    out = [f'<path d="M0 {y+3} Q400 {y+14} 800 {y+3}" stroke="#ffffffaa" stroke-width="1.4" fill="none"/>']
    n = 14; fw = W / n
    for i in range(n):
        x = i * fw + 4; w = fw - 8; c = colors[i % len(colors)]
        sag = 11 * math.sin(math.pi * (i + .5) / n)
        top = y + 3 + sag; h = 30
        # flag with scalloped bottom
        sc = ''.join(f'q{w/8:.1f} 5 {w/4:.1f} 0' for _ in range(4))
        out.append(f'<path d="M{x:.1f} {top:.1f}h{w:.1f}v{h}{"".join(f"q{-w/8:.1f} 5 {-w/4:.1f} 0" for _ in range(4))}z" fill="{c}" opacity=".92"/>')
        cx = x + w / 2; cy = top + h / 2
        out.append(f'<path d="M{cx:.1f} {cy-8:.1f}l5 8l-5 8l-5-8z" fill="#000" opacity=".28"/>')
        out.append(f'<circle cx="{cx-w/3:.1f}" cy="{cy-6:.1f}" r="2" fill="#000" opacity=".28"/><circle cx="{cx+w/3:.1f}" cy="{cy-6:.1f}" r="2" fill="#000" opacity=".28"/>')
        out.append(f'<circle cx="{cx-w/3:.1f}" cy="{cy+6:.1f}" r="2" fill="#000" opacity=".28"/><circle cx="{cx+w/3:.1f}" cy="{cy+6:.1f}" r="2" fill="#000" opacity=".28"/>')
    return ''.join(out)

PAPEL = ["#e6007e", "#ff8a00", "#ffd200", "#2fb34a", "#00a6d6", "#8a3fd1"]

PATTERNS = {
 "talavera": ('<pattern id="pt" width="48" height="48" patternUnits="userSpaceOnUse"><rect width="48" height="48" fill="none" stroke="#ffffff" stroke-opacity=".18"/>'
              '<g fill="none" stroke="#f4f1e6" stroke-opacity=".32" stroke-width="1.6"><circle cx="24" cy="24" r="5"/><path d="M24 6q7 9 0 13q-7-4 0-13zM24 42q7-9 0-13q-7 4 0 13zM6 24q9 7 13 0q-4-7-13 0zM42 24q-9 7-13 0q4-7 13 0z"/>'
              '<path d="M0 8a8 8 0 0 0 8-8M40 0a8 8 0 0 0 8 8M48 40a8 8 0 0 0-8 8M8 48a8 8 0 0 0-8-8"/></g><g fill="#ffcf3d" fill-opacity=".35"><circle cx="24" cy="24" r="2"/></g></pattern>'),
 "seigaiha": ('<pattern id="pt" width="40" height="20" patternUnits="userSpaceOnUse"><g fill="none" stroke="#e6b450" stroke-opacity=".16" stroke-width="1.3">'
              + ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}"/>' for cx, cy in ((0, 20), (40, 20), (20, 10), (20, 30)) for r in (18, 13, 8)) + '</g></pattern>'),
 "deco": ('<pattern id="pt" width="60" height="30" patternUnits="userSpaceOnUse"><g fill="none" stroke="#d8b25a" stroke-opacity=".2" stroke-width="1.2">'
          '<path d="M0 30a30 30 0 0 1 60 0M10 30a20 20 0 0 1 40 0M20 30a10 10 0 0 1 20 0M30 0v30"/><path d="M-30 15a30 30 0 0 1 60 0M30 15a30 30 0 0 1 60 0" transform="translate(0 -15)"/></g></pattern>'),
 "check": ('<pattern id="pt" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="20" height="20" fill="#fff" fill-opacity=".05"/><rect x="20" y="20" width="20" height="20" fill="#fff" fill-opacity=".05"/></pattern>'),
 "waves": ('<pattern id="pt" width="80" height="26" patternUnits="userSpaceOnUse"><path d="M0 13q10-9 20 0t20 0t20 0t20 0" fill="none" stroke="#bff4ff" stroke-opacity=".18" stroke-width="1.6"/></pattern>'),
 "books": ('<pattern id="pt" width="120" height="60" patternUnits="userSpaceOnUse"><g fill="#000" fill-opacity=".18">'
           + ''.join(f'<rect x="{x}" y="{60-h}" width="{w}" height="{h}" rx="1"/>' for x, w, h in ((2, 9, 50), (13, 7, 44), (22, 11, 54), (35, 8, 40), (45, 10, 52), (57, 6, 46), (65, 12, 56), (79, 9, 42), (90, 8, 50), (100, 11, 47), (113, 6, 53)))
           + '</g><path d="M0 59h120" stroke="#e7c58a" stroke-opacity=".25"/></pattern>'),
}

def make(key, grad, icons, colors, seed, extra=None, op=.5, papel_on=False, pattern=None, embers=False, sunset=None, scrim=.5):
    rnd = random.Random(seed)
    stops = ''.join(f'<stop offset="{i/(len(grad)-1):.2f}" stop-color="{c}"/>' for i, c in enumerate(grad))
    defs = f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="1">{stops}</linearGradient>'
    defs += f'<radialGradient id="s" cx=".5" cy=".55" r=".55"><stop offset="0" stop-color="#000" stop-opacity="{scrim}"/><stop offset=".65" stop-color="#000" stop-opacity="{scrim*0.45:.2f}"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
    defs += ''.join(f'<symbol id="i-{n}" overflow="visible"><g fill="none" stroke-linecap="round" stroke-linejoin="round">{I[n]}</g></symbol>' for n in icons)
    body = '<rect width="800" height="240" fill="url(#g)"/>'
    if pattern:
        defs += PATTERNS[pattern]; body += '<rect width="800" height="240" fill="url(#pt)"/>'
    if embers:
        defs += '<filter id="bl"><feGaussianBlur stdDeviation="2"/></filter>'
        body += '<g filter="url(#bl)">' + ''.join(f'<circle cx="{rnd.uniform(0,800):.0f}" cy="{rnd.uniform(120,240):.0f}" r="{rnd.uniform(1.5,4):.1f}" fill="{rnd.choice(["#ff7a1a","#ffb03b","#ff4d1a"])}" opacity="{rnd.uniform(.35,.8):.2f}"/>' for _ in range(70)) + '</g>'
        body += '<rect y="150" width="800" height="90" fill="url(#eg)"/>'
        defs += '<linearGradient id="eg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff5a1a" stop-opacity="0"/><stop offset="1" stop-color="#ff5a1a" stop-opacity=".28"/></linearGradient>'
    if sunset:
        body += f'<circle cx="400" cy="250" r="120" fill="{sunset}" opacity=".35"/><circle cx="400" cy="250" r="170" fill="{sunset}" opacity=".12"/>'
    # icons on a jittered grid
    cols, rows = 11, 4
    names = list(icons)
    k = 0
    for r in range(rows):
        for c in range(cols):
            x = (c + .5) * W / cols + rnd.uniform(-12, 12) + (18 if r % 2 else -18)
            y = (r + .5) * H / rows + rnd.uniform(-8, 8) + (30 if papel_on else 0) * (1 - r / rows)
            nm = names[(k + rnd.randint(0, len(names) - 1)) % len(names)]; k += 1
            body += icon(nm, x, y, rnd.uniform(30, 40), rnd.uniform(-25, 25), rnd.choice(colors), op)
    if extra: body += extra
    body += '<rect width="800" height="240" fill="url(#s)"/>'
    if papel_on:
        body += papel(papel_on if isinstance(papel_on, list) else PAPEL)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 240" preserveAspectRatio="xMidYMin slice"><defs>{defs}</defs>{body}</svg>'
    return svg

CREAM = "#fff4dc"
V = {
 "grill-at-the-estates": dict(grad=["#1a120e", "#4a1d10", "#7a2e12"], icons=["flame", "steak", "grill", "burger", "egg", "coffee"], colors=["#ffb36b", "#ffd9a8"], embers=True),
 "balance": dict(grad=["#173a2c", "#2e5e44", "#4d7a4a"], icons=["coffee", "avocado", "leaf", "croissant", "lemon", "carrot"], colors=["#e9f5d0", "#c8e6a0", CREAM]),
 "balche": dict(grad=["#04505c", "#0a7d86", "#13a0a0"], icons=["pizza", "palm", "margarita", "sun", "coconut", "lime"], colors=["#fff6c9", "#bff4ee", "#ffd0a0"], papel_on=True),
 "cafe-del-lago": dict(grad=["#5e2a12", "#93441d", "#c06a2b"], icons=["concha", "egg", "coffee", "chile", "avocado", "sun"], colors=["#ffe7b8", "#fff4dc", "#ffc48a"], papel_on=True),
 "chiringuito": dict(grad=["#5c0e10", "#9a1f18", "#c94a1a"], icons=["paella", "wine", "lemon", "olive", "shrimp", "sun"], colors=["#ffd23f", "#ffe9a8", CREAM]),
 "la-cantina": dict(grad=["#0b1f57", "#16338a"], icons=["agave", "margarita", "chile", "beer", "lime", "taco"], colors=["#ffd23f", "#ffffff", "#ff8fc7"], papel_on=True, pattern="talavera", op=.45),
 "ola-mulata": dict(grad=["#06394d", "#0b6276", "#119097"], icons=["shrimp", "fish", "wave", "lime", "chile", "coconut"], colors=["#ffd7e9", "#c9fbff", "#fff3b0"], papel_on=True),
 "samba": dict(grad=["#3e1350", "#7a1f5c", "#b63a54"], icons=["pineapple", "music", "coffee", "egg", "taco", "pizza", "flower", "sushi"], colors=["#ffd23f", "#9ff0e2", "#ffc2e0"]),
 "sweet-paris": dict(grad=["#3e1229", "#6c2244", "#9a3a5c"], icons=["crepe", "whisk", "strawberry", "croissant", "coffee", "icecream"], colors=["#ffd1e3", CREAM, "#ffb3c7"]),
 "sky-garden": dict(grad=["#0f3b4f", "#1e5c4a", "#3c7a3a"], icons=["leaf", "flower", "sun", "martini", "palm", "lemon"], colors=["#e8ffd0", "#ffe39a", "#ffd0e8"]),
 "tacos-break": dict(grad=["#6e1d08", "#a83a12", "#d4621b"], icons=["taco", "chile", "lime", "avocado", "beer", "agave"], colors=["#fff1c2", "#ffe066", "#c6f5a6"], papel_on=True),
 "the-green-table": dict(grad=["#163d2b", "#2b6340", "#4b8a4c"], icons=["leaf", "avocado", "lemon", "carrot", "egg", "coffee"], colors=["#efffd8", "#d2f0a8", CREAM]),
 "bistro-bleu": dict(grad=["#0a1636", "#15306b", "#1f4590"], icons=["croissant", "wine", "champagne", "sparkle", "whisk", "strawberry"], colors=["#e8c97a", "#f5ecd2"]),
 "gong": dict(grad=["#140a0b", "#45090f", "#7a0f19"], icons=["lantern", "bowl", "dumpling", "sushi", "fish"], colors=["#e6b450", "#ffd9a0"], pattern="seigaiha"),
 "puerto-manjar": dict(grad=["#04263b", "#08475f", "#0c6a7a"], icons=["fish", "shrimp", "wave", "lime", "sun", "chile"], colors=["#ffe7a8", "#bff0ff", "#ffc2a8"], papel_on=["#0aa5c9", "#ffd23f", "#ff6b4a", "#2fb3a0", "#e6007e"], op=.45),
 "quinto": dict(grad=["#0c0c0c", "#1f140f", "#3a1a0c"], icons=["steak", "flame", "wine", "grill"], colors=["#ffb36b", "#ffe0b8"], embers=True),
 "the-burger": dict(grad=["#3e0a0c", "#7a1416", "#a52a1d"], icons=["burger", "fries", "icecream", "beer"], colors=["#ffd23f", "#fff1d6"], pattern="check"),
 "tramonto": dict(grad=["#3a1336", "#a2402c", "#e08a35"], icons=["pasta", "wine", "olive", "lemon", "pizza"], colors=["#fff0c9", "#ffd38a"], sunset="#ffcf6a"),
 "brezza": dict(grad=["#082d55", "#14558f", "#2380b8"], icons=["lemon", "olive", "fish", "wine", "wave", "sun"], colors=["#ffe66b", "#ffffff", "#bfe4ff"]),
 "pool-bars": dict(grad=["#035566", "#078a9c", "#11b2b8"], icons=["margarita", "coconut", "palm", "sun", "beer", "pineapple"], colors=["#fff6c9", "#ffffff", "#ffd0a0"], pattern="waves", papel_on=True),
 "grand-lobby-bar": dict(grad=["#081f22", "#123c40", "#1d5a5a"], icons=["martini", "champagne", "tumbler", "sparkle", "lime"], colors=["#e8c97a", "#d8f2ec"]),
 "grand-vista-bar": dict(grad=["#1c1640", "#7a2f55", "#e07a3a"], icons=["martini", "palm", "sun", "margarita", "champagne"], colors=["#ffe7b0", "#ffd0e0"], sunset="#ffc75a"),
 "library-bar": dict(grad=["#1e110a", "#3d2214", "#5a3320"], icons=["book", "tumbler", "wine", "sparkle"], colors=["#e7c58a", "#f5e6c8"], pattern="books"),
 "blue-nautique-bar": dict(grad=["#041c3a", "#0a3a6e", "#11609a"], icons=["anchor", "wave", "margarita", "beer", "fish", "sun", "coconut"], colors=["#ffffff", "#bfe8ff", "#ffe08a"], pattern="waves"),
 "tres-aromas": dict(grad=["#2a0b1e", "#5a1236", "#8a1c3c"], icons=["agave", "chile", "corn", "sparkle", "wine", "flame"], colors=["#e8c27a", "#ffd1e0"], pattern="talavera", op=.4),
 "par-break": dict(grad=["#123a22", "#24603a", "#3f8a4c"], icons=["golf", "coffee", "burger", "beer", "egg", "sun"], colors=["#fff6d6", "#d9f5b8"]),
 "salum": dict(grad=["#05627a", "#0d93a0", "#e0a060"], icons=["taco", "coconut", "beer", "corn", "icecream", "sun", "palm", "champagne"], colors=["#fff6c9", "#ffffff", "#ffd0a0"], papel_on=True),
 "luxxe-bar": dict(grad=["#08080a", "#1a1610", "#2e2617"], icons=["martini", "champagne", "sparkle", "tumbler"], colors=["#d8b25a", "#f1dfa8"], pattern="deco"),
 "brio": dict(grad=["#2a1f3d", "#4a3a5e", "#7a5a6e"], icons=["lotus", "stones", "candle", "leaf", "drop", "flower"], colors=["#f6e6ff", "#ffe3d0", CREAM]),
 "spatium": dict(grad=["#0d2e2a", "#1d4d44", "#3a6e5a"], icons=["leaf", "lotus", "drop", "stones", "palm", "flower"], colors=["#e0fff0", "#d0f0ff", CREAM]),
 "spa-at-the-estates": dict(grad=["#1d2b3a", "#34506a", "#5a7a8a"], icons=["drop", "wave", "stones", "leaf", "lotus", "candle"], colors=["#e0f4ff", "#fff4dc", "#d8ffe8"]),
 "santuario": dict(grad=["#160a24", "#2e1342", "#4a1f5a"], icons=["champagne", "martini", "sparkle", "tumbler", "music"], colors=["#e6c27a", "#f3dcff"]),
 "vidanta-vallarta-course": dict(grad=["#0b2e1c", "#16553a", "#2c7a4a"], icons=["golf", "sun", "palm", "wave", "leaf"], colors=["#f3ffd8", "#ffffff", "#d9f5b8"]),
 "the-nayar-course": dict(grad=["#14321c", "#2a5a2e", "#5a7a34"], icons=["golf", "leaf", "sun", "palm"], colors=["#fff6d6", "#e8ffc8"]),
 "the-lakes-course": dict(grad=["#071a33", "#0e2e52", "#1a4a5e"], icons=["golf", "sparkle", "wave", "leaf"], colors=["#fff3b0", "#ffffff", "#c9f0ff"], sunset="#ffd86a"),
 "par-tee-zone": dict(grad=["#0a1f2e", "#123a4a", "#1f6a5a"], icons=["golf", "sparkle", "beer", "sun"], colors=["#b8ffe0", "#ffffff", "#ffe08a"]),
 "cirque-du-soleil-ludo": dict(grad=["#06142e", "#0b2f5a", "#0f5a7a"], icons=["wave", "sparkle", "wave", "sparkle", "sun"], colors=["#9fe7ff", "#ffffff", "#ffd36a"]),
}

def all_bgs():
    out = {}
    for i, (k, v) in enumerate(V.items()):
        svg = make(k, seed=i * 7 + 3, **v)
        import urllib.parse
        out[k] = "data:image/svg+xml," + urllib.parse.quote(svg.replace('"', "'"), safe=" =/:;,.-()'")
    return out

if __name__ == "__main__":
    import os
    os.makedirs("/tmp/bgs", exist_ok=True)
    for i, (k, v) in enumerate(V.items()):
        open(f"/tmp/bgs/{k}.svg", "w").write(make(k, seed=i * 7 + 3, **v))
    print(sum(len(x) for x in all_bgs().values()))
