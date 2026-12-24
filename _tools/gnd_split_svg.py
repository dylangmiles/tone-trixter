"""Render the Rev A ground split (GNDA vs GNDD on the In2.Cu GND plane) as an accessible SVG.

Rev A board: git -C ../daisy show aeb49e3:pcb/tone_trixter.kicad_pcb > revA.kicad_pcb
Run with KiCad's bundled python:  python3 gnd_split_svg.py revA.kicad_pcb out.svg 700 296 560 668
(last four args = DIGITAL / ANALOG label positions in px)
Drawn from the PARTS side (bottom view, X mirrored) so it matches the photos and JLC's render.
Analog = solid pale fill, digital = hatching: the two read apart by pattern + brightness, not hue.
"""
import sys, math, pcbnew

brd = pcbnew.LoadBoard(sys.argv[1])
out = sys.argv[2]
mm = pcbnew.ToMM

bb = brd.GetBoardEdgesBoundingBox()
X0, Y0 = mm(bb.GetX()), mm(bb.GetY())
W, H = mm(bb.GetWidth()), mm(bb.GetHeight())
S = 10.0                     # px per mm
M = 40                       # margin px
LEG = 120                    # legend band height px
VW, VH = W * S + 2 * M, H * S + 2 * M + LEG


def P(x, y):                 # board nm -> svg px, mirrored (bottom view)
    return (M + (W - (mm(x) - X0)) * S, M + (mm(y) - Y0) * S)


def poly_path(sp):           # SHAPE_POLY_SET -> svg path d (outlines + holes)
    d = []
    for i in range(sp.OutlineCount()):
        rings = [sp.Outline(i)] + [sp.Hole(i, h) for h in range(sp.HoleCount(i))]
        for r in rings:
            pts = [P(r.CPoint(k).x, r.CPoint(k).y) for k in range(r.PointCount())]
            if pts:
                d.append("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z")
    return " ".join(d)


# board outline
outline = pcbnew.SHAPE_POLY_SET()
brd.GetBoardPolygonOutlines(outline, True)
outline_d = poly_path(outline)

# ground plane fills on the inner GND layer
gnd = {}
for z in brd.Zones():
    if z.GetNetname() in ("GNDA", "GNDD") and z.IsOnLayer(pcbnew.In2_Cu):
        gnd[z.GetNetname()] = poly_path(z.GetFilledPolysList(pcbnew.In2_Cu))

# tracks (all copper layers), drawn faint for texture
tracks = []
for t in brd.GetTracks():
    if t.GetClass() in ("PCB_TRACK", "PCB_ARC"):
        (x1, y1), (x2, y2) = P(t.GetStart().x, t.GetStart().y), P(t.GetEnd().x, t.GetEnd().y)
        tracks.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke-width="{max(mm(t.GetWidth())*S,1.2):.1f}"/>')
    elif t.GetClass() == "PCB_VIA":
        x, y = P(t.GetPosition().x, t.GetPosition().y)
        tracks.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" class="via"/>')

# pads + bottom silkscreen outlines of each footprint
pads, silk = [], []
for f in brd.GetFootprints():
    for p in f.Pads():
        b = p.GetBoundingBox()
        (xa, ya), (xb, yb) = P(b.GetLeft(), b.GetTop()), P(b.GetRight(), b.GetBottom())
        x, w = min(xa, xb), abs(xb - xa)
        y, h = min(ya, yb), abs(yb - ya)
        if p.GetShape() == pcbnew.PAD_SHAPE_CIRCLE:
            pads.append(f'<circle cx="{x+w/2:.1f}" cy="{y+h/2:.1f}" r="{w/2:.1f}"/>')
        else:
            pads.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="1"/>')
    for g in f.GraphicalItems():
        if g.GetLayer() not in (pcbnew.B_SilkS, pcbnew.B_Fab) or g.GetClass() != "PCB_SHAPE":
            continue
        if g.GetShape() == pcbnew.SHAPE_T_SEGMENT:
            (x1, y1), (x2, y2) = P(g.GetStart().x, g.GetStart().y), P(g.GetEnd().x, g.GetEnd().y)
            silk.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
        elif g.GetShape() == pcbnew.SHAPE_T_RECT:
            (x1, y1), (x2, y2) = P(g.GetStart().x, g.GetStart().y), P(g.GetEnd().x, g.GetEnd().y)
            silk.append(f'<rect x="{min(x1,x2):.1f}" y="{min(y1,y2):.1f}" width="{abs(x2-x1):.1f}" height="{abs(y2-y1):.1f}" fill="none"/>')
        elif g.GetShape() == pcbnew.SHAPE_T_CIRCLE:
            x, y = P(g.GetCenter().x, g.GetCenter().y)
            silk.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{mm(g.GetRadius())*S:.1f}" fill="none"/>')


def ref_xy(r, dx=0, dy=0):
    p = brd.FindFootprintByReference(r).GetPosition()
    x, y = P(p.x, p.y)
    return x + dx, y + dy


# plain-words part labels: (ref, text, dx, dy) offsets in px from the part centre
LABELS = [("J1", "guitar in", 0, -10), ("J2", "output", 0, -10), ("J8", "mic / XLR", 0, -64),
          ("U4", "Daisy Seed (brain)", 0, 8), ("J10", "microSD", 0, 54), ("U7", "48 V phantom", 30, 88),
          ("U5", "headphone amp", 0, 34), ("U6", "mic preamp", 0, 34), ("SW1", "knob", 0, 0)]
label_svg = []
for r, txt, dx, dy in LABELS:
    x, y = ref_xy(r, dx, dy)
    label_svg.append(f'<text x="{x:.0f}" y="{y:.0f}" class="part">{txt}</text>')

nx, ny = ref_xy("NT1")
# big region labels (px, tuned by eye against the render)
RX_D, RY_D = float(sys.argv[3]) if len(sys.argv) > 3 else 400, float(sys.argv[4]) if len(sys.argv) > 4 else 300
RX_A, RY_A = float(sys.argv[5]) if len(sys.argv) > 5 else 1000, float(sys.argv[6]) if len(sys.argv) > 6 else 640

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VW:.0f} {VH:.0f}" width="{VW:.0f}" height="{VH:.0f}" role="img"
 aria-labelledby="t d" font-family="-apple-system, Segoe UI, Helvetica, Arial, sans-serif">
<title id="t">Tone Trixie Rev A — the ground plane split in two</title>
<desc id="d">The Rev A circuit board seen from the parts side, with its inner ground plane drawn over it. The digital
ground (hatched) covers the upper part of the board: the 48 volt phantom supply, the microSD slot, the headphone amp
and half of the Daisy. The analog ground (solid) covers the lower part: the guitar input, the mic and XLR input, the
mic preamp and the output. The two meet at exactly one point, marked with a diamond.</desc>
<defs>
  <pattern id="hatch" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <rect width="9" height="9" fill="#1d2a3a"/><line x1="0" y1="0" x2="0" y2="9" stroke="#a9c4e8" stroke-width="3"/>
  </pattern>
  <filter id="halo"><feMorphology operator="dilate" radius="2" in="SourceAlpha" result="d"/>
    <feFlood flood-color="#0d1216"/><feComposite in2="d" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<style>
  .part {{ font-size: 17px; fill: #ffffff; text-anchor: middle; font-weight: 600; filter: url(#halo); }}
  .big  {{ font-size: 30px; fill: #ffffff; font-weight: 800; letter-spacing: 1px; filter: url(#halo); }}
  .sub  {{ font-size: 18px; fill: #e9eef2; filter: url(#halo); }}
  .leg  {{ font-size: 19px; fill: #e9eef2; }}
  .via  {{ fill: #0d1216; stroke: #c9a24a; stroke-width: 1; }}
</style>
<rect width="{VW:.0f}" height="{VH:.0f}" rx="14" fill="#11161a"/>
<path d="{outline_d}" fill="#1c3527" stroke="#7a8a7f" stroke-width="2"/>
<path d="{gnd.get('GNDD','')}" fill="url(#hatch)" fill-rule="evenodd" opacity="0.92"/>
<path d="{gnd.get('GNDA','')}" fill="#d9d2b4" fill-rule="evenodd" opacity="0.78"/>
<g stroke="#c9a24a" stroke-linecap="round" opacity="0.55">{"".join(tracks)}</g>
<clipPath id="brd"><path d="{outline_d}"/></clipPath>
<g stroke="#f2f2f2" stroke-width="1.4" opacity="0.55" clip-path="url(#brd)">{"".join(silk)}</g>
<g fill="#e6c76a" stroke="#0d1216" stroke-width="0.8">{"".join(pads)}</g>
<path d="{outline_d}" fill="none" stroke="#9fb0a4" stroke-width="2.5"/>
{"".join(label_svg)}
<g>
  <path d="M{nx:.0f},{ny-16:.0f} L{nx+16:.0f},{ny:.0f} L{nx:.0f},{ny+16:.0f} L{nx-16:.0f},{ny:.0f} Z" fill="#ffffff" stroke="#0d1216" stroke-width="3"/>
  <line x1="{nx+12:.0f}" y1="{ny-12:.0f}" x2="{nx+70:.0f}" y2="{ny-80:.0f}" stroke="#ffffff" stroke-width="3"/>
  <text x="{nx+76:.0f}" y="{ny-84:.0f}" class="sub" font-weight="700">the one place they meet</text>
</g>
<text x="{RX_D:.0f}" y="{RY_D:.0f}" class="big" text-anchor="middle">DIGITAL GROUND</text>
<text x="{RX_D:.0f}" y="{RY_D+26:.0f}" class="sub" text-anchor="middle">power, memory card, display bus</text>
<text x="{RX_A:.0f}" y="{RY_A:.0f}" class="big" text-anchor="middle">ANALOG GROUND</text>
<text x="{RX_A:.0f}" y="{RY_A+26:.0f}" class="sub" text-anchor="middle">guitar in, mic in, output</text>
<g transform="translate({M},{H*S+2*M+18})">
  <rect width="54" height="34" fill="url(#hatch)" stroke="#9fb0a4"/><text x="68" y="24" class="leg"><tspan font-weight="700">Digital ground</tspan> (hatched): the noisy side</text>
  <rect x="520" width="54" height="34" fill="#d9d2b4" stroke="#9fb0a4"/><text x="588" y="24" class="leg"><tspan font-weight="700">Analog ground</tspan> (solid): the quiet side</text>
  <path transform="translate(1040,17)" d="M0,-14 L14,0 L0,14 L-14,0 Z" fill="#fff" stroke="#0d1216" stroke-width="2"/><text x="1066" y="24" class="leg">the one join</text>
  <text x="0" y="74" class="leg" opacity="0.8">Tone Trixie Rev A, seen from the parts side. Inner ground plane drawn over the real tracks and pads.</text>
</g>
</svg>'''
open(out, "w").write(svg)
print("wrote", out, f"{VW:.0f}x{VH:.0f}", "NT1 at", round(nx), round(ny), {k: len(v) for k, v in gnd.items()})
