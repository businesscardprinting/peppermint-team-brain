"""Print Peppermint brand films: house-v3 RenderScript builder for Creatomate.

v3 = v2 type system (kickoff §4) + Austin's 2026-10-01 direction:
  * hyperreal STILLS only (portfolio look); motion = slow Creatomate push/drift on 4K plates.
    No AI-animated video.
  * all positions in plain % (no calc), sizes in vh / vw, so one script renders 4K and 1080.
"""
import json, sys

INTER = "https://cdn.jsdelivr.net/fontsource/fonts/inter@5.2.5/latin-{w}-normal.ttf"
FONTS = [
    {"family": "Instrument Serif", "weight": 400, "style": "normal",
     "source": "https://raw.githubusercontent.com/google/fonts/main/ofl/instrumentserif/InstrumentSerif-Regular.ttf"},
    {"family": "Instrument Serif", "weight": 400, "style": "italic",
     "source": "https://raw.githubusercontent.com/google/fonts/main/ofl/instrumentserif/InstrumentSerif-Italic.ttf"},
] + [{"family": "Inter", "weight": w, "style": "normal", "source": INTER.format(w=w)} for w in (400, 500, 600)]

INK, CREAM, CORAL = "#000000", "#F0EBE0", "#FF4F5E"
CREAM70, CREAM40 = "rgba(240,235,224,0.70)", "rgba(240,235,224,0.40)"
LOGO_DARK = "https://www.printpeppermint.com/assets/pp-logo-2025-dark-CradkHXb.png"
NBSP = " "

# grid per kickoff §4.4/4.6.  ml = left margin %, base = baseline of the lower-left type block (% of height)
ASPECT = {
    "16x9": dict(w=3840, h=2160, ml="7.5%", base=92.0, unit="vh",
                 statement=10.5, title=7.5, eyebrow=1.7, label=2.1, subs=3.0, url=2.2),
    "9x16": dict(w=1080, h=1920, ml="6%", base=75.0, unit="vw",
                 statement=10, title=9, eyebrow=2.6, label=3.3, subs=4.4, url=3.8),
    "1x1":  dict(w=1080, h=1080, ml="6%", base=90.0, unit="vw",
                 statement=9, title=7.5, eyebrow=2.4, label=3.0, subs=4.0, url=3.4),
    "4x5":  dict(w=1080, h=1350, ml="6%", base=88.0, unit="vw",
                 statement=9.5, title=8, eyebrow=2.5, label=3.1, subs=4.2, url=3.6),
}


def sz(a, role):
    return f"{a[role]}{a['unit']}"


def as_pct_h(a, v):
    """convert a size in the aspect's unit to % of frame height"""
    return v if a["unit"] == "vh" else v * a["w"] / a["h"]


def enter(delay=0.0):
    return [{"type": "fade", "time": round(delay, 3), "duration": 0.7, "easing": "cubic-out"},
            {"type": "slide", "time": round(delay, 3), "duration": 0.7, "easing": "cubic-out",
             "direction": "90°", "distance": "2.5%", "fade": False}]


def motion(el, dur, rise=1.5, t_in=0.7, t_out=0.3):
    """Keyframed fade + small upward drift in, plain fade out (kickoff §4.5)."""
    el["opacity"] = [{"time": 0, "value": "0%"}, {"time": t_in, "value": "100%", "easing": "cubic-out"},
                     {"time": round(dur - t_out, 3), "value": "100%"}, {"time": round(dur, 3), "value": "0%", "easing": "linear"}]
    y = float(str(el["y"]).rstrip("%"))
    el["y"] = [{"time": 0, "value": f"{round(y + rise, 2)}%"}, {"time": t_in, "value": f"{y}%", "easing": "cubic-out"}]
    return el


def exit_():
    return [{"type": "fade", "time": "end", "duration": 0.3, "reverse": True}]


def text(name, track, body, family, weight, size, color, x, y, w, xa="0%", ya="100%",
         style="normal", tracking="0%", leading="100%", t=0.25, dur=None, case=None):
    el = {"type": "text", "name": name, "track": track, "time": round(t, 3), "text": body,
          "font_family": family, "font_weight": str(weight), "font_style": style,
          "font_size": size, "letter_spacing": tracking, "line_height": leading,
          "fill_color": color, "x": x, "y": y, "width": w,
          "x_anchor": xa, "y_anchor": ya, "x_alignment": xa, "y_alignment": ya,
          }
    if dur:
        el["duration"] = round(dur, 3)
        motion(el, dur)
    if case:
        el["text_transform"] = case
    return el


def title(a, body, t, dur, lines=1, track=10):
    body = body.replace("[i]", "[style italic]").replace("[/i]", "[/style]")
    return text("Title", track, body, "Instrument Serif", 400, sz(a, "title"), CREAM,
                a["ml"], f"{a['base']}%", "70%", tracking="-1%", t=t, dur=dur)


def eyebrow(a, body, t, dur, title_lines=1, track=11, color=CORAL):
    y = a["base"] - as_pct_h(a, a["title"]) * title_lines - 1.8
    return text("Eyebrow", track, body, "Inter", 500, sz(a, "eyebrow"), color,
                a["ml"], f"{round(y, 2)}%", "70%", tracking="16%", leading="120%",
                t=t + 0.12, dur=dur - 0.12, case="uppercase")


def label(a, body, t, dur, track=12):
    return text("Label", track, body.replace("<nbsp>", NBSP), "Inter", 400, sz(a, "label"), CREAM,
                a["ml"], f"{a['base']}%", "60%", leading="135%", t=t, dur=dur)


def statement(a, body, t, dur, track=13):
    return text("Statement", track, body, "Instrument Serif", 400, sz(a, "statement"), CREAM,
                "50%", "50%", "80%", xa="50%", ya="50%", tracking="-1%", t=t, dur=dur)


def subtitle(a, body, t, dur, track=14):
    return text("Subtitle", track, body, "Inter", 500, sz(a, "subs"), CREAM,
                "50%", "69%", "80%", xa="50%", ya="0%", leading="125%", t=t, dur=dur)


def plate(src, t, dur, zoom=(100, 105), drift=(0, 0), track=1, band=None, fade_in=0.6):
    """Hyperreal still with a slow camera move: push (zoom) + optional lateral drift in %."""
    el = {"type": "image", "name": "Plate", "track": track, "time": round(t, 3), "duration": round(dur, 3),
          "source": src, "fit": "cover", "x": "50%", "y": "50%", "width": "100%", "height": "100%",
          "animations": [{"type": "fade", "time": 0, "duration": fade_in}]}
    if band:
        el.update({"y": band[0], "height": band[1]})
    kf = [{"time": 0, "value": f"{zoom[0]}%"}, {"time": round(dur, 3), "value": f"{zoom[1]}%", "easing": "sinusoidal-in-out"}]
    el.update({"x_scale": kf, "y_scale": kf})
    if drift != (0, 0):
        el["x"] = [{"time": 0, "value": f"{50 + drift[0]}%"}, {"time": round(dur, 3), "value": f"{50 + drift[1]}%", "easing": "sinusoidal-in-out"}]
    return el


def end_card(a, url, t, dur, track=20):
    logo_w = "26%" if a["w"] > a["h"] else "62%"
    rule_w = "4vh" if a["unit"] == "vh" else "9vw"
    return [
        {"type": "image", "name": "End-logo", "track": track, "time": round(t, 3), "duration": round(dur, 3),
         "source": LOGO_DARK, "width": logo_w, "height": "10%", "fit": "contain", "x": "50%", "y": "44%",
         "animations": [{"type": "fade", "time": 0, "duration": 0.7, "easing": "cubic-out"}]},
        {"type": "shape", "name": "End-rule", "track": track + 1, "time": round(t + 0.3, 3), "duration": round(dur - 0.3, 3),
         "path": "M 0 0 L 100 0 L 100 100 L 0 100 Z", "fill_color": CREAM40,
         "width": rule_w, "height": "0.1vh", "x": "50%", "y": "50.5%",
         "animations": [{"type": "fade", "time": 0, "duration": 0.5}]},
        {"type": "text", "name": "End-url", "track": track + 2, "time": round(t + 0.45, 3), "duration": round(dur - 0.45, 3),
         "text": url, "font_family": "Inter", "font_weight": "500", "font_size": sz(a, "url"),
         "letter_spacing": "4%", "fill_color": CREAM70, "x": "50%", "y": "53%", "width": "86%",
         "x_alignment": "50%", "y_anchor": "0%", "animations": [{"type": "fade", "time": 0, "duration": 0.6}]},
    ]


def root(a, elements, total, audio=None):
    els = list(elements)
    if audio:
        els.append({"type": "audio", "name": "Mix", "track": 30, "time": 0, "source": audio, "duration": "media"})
    return {"output_format": "mp4", "width": a["w"], "height": a["h"], "frame_rate": 24,
            "fill_color": INK, "duration": round(total, 3), "fonts": FONTS, "elements": els}


def proof_3s(src):
    a = ASPECT["16x9"]
    return root(a, [plate(src, 0, 3, zoom=(100, 103)), title(a, "Steel takes no [i]foil.[/i]", 0.3, 2.6)], 3.0)


def type_test_card(aspect, src):
    a = ASPECT[aspect]
    vertical = a["h"] > a["w"]
    band = ("47%", "40%") if vertical else None
    els = [plate(src, 0, 8.6, band=band)]
    if vertical:
        els += [
            text("Eyebrow", 11, "Metal business cards", "Inter", 500, sz(a, "eyebrow"), CORAL,
                 a["ml"], "13.5%", "80%", ya="0%", tracking="16%", leading="120%", t=0.37, dur=2.88, case="uppercase"),
            text("Title", 10, "Steel takes\nno [style italic]foil.[/style]", "Instrument Serif", 400, sz(a, "title"),
                 CREAM, a["ml"], "17%", "80%", ya="0%", tracking="-1%", t=0.25, dur=3.0),
            subtitle(a, "Steel won't take foil. It won't take\na letterpress bite or an emboss.", 3.5, 2.8),
        ]
    else:
        els += [
            title(a, "Steel takes no [i]foil.[/i]", 0.25, 3.0),
            eyebrow(a, "Metal business cards", 0.25, 3.0),
            label(a, "Black stainless, brushed · laser engraved\n0.5<nbsp>mm standard · 0.8<nbsp>mm on request", 3.5, 2.8),
        ]
    els += [{"type": "shape", "name": "Scrim", "track": 5, "time": 6.4, "duration": 2.2,
             "path": "M 0 0 L 100 0 L 100 100 L 0 100 Z", "fill_color": "rgba(0,0,0,0.72)",
             "width": "100%", "height": "100%", "x": "50%", "y": "50%",
             "animations": [{"type": "fade", "time": 0, "duration": 0.4}]},
            statement(a, "Nobody keeps\na link.", 6.6, 2.0)]
    els += end_card(a, "printpeppermint.com" if vertical else "printpeppermint.com/business-cards/metal", 8.9, 3.1)
    return root(a, els, 12.0)


if __name__ == "__main__":
    which = sys.argv[1]
    if which == "proof":
        out = proof_3s(sys.argv[2])
    else:
        out = type_test_card(sys.argv[2], sys.argv[3])
    print(json.dumps(out, ensure_ascii=False, indent=1))


# ---- house-v3.1 additions (Austin R2 notes, 2026-10-01) ----
def clip(src, t, dur, track=1, fade_in=0.5, trim=0.0, zoom=(100, 102)):
    """AI-animated still (real-camera-style move) as a full-frame plate; audio stripped."""
    el = {"type": "video", "name": "Clip", "track": track, "time": round(t, 3), "duration": round(dur, 3),
          "source": src, "fit": "cover", "x": "50%", "y": "50%", "width": "100%", "height": "100%",
          "volume": "0%", "trim_start": round(trim, 3),
          "animations": [{"type": "fade", "time": 0, "duration": fade_in}]}
    kf = [{"time": 0, "value": f"{zoom[0]}%"}, {"time": round(dur, 3), "value": f"{zoom[1]}%", "easing": "linear"}]
    el.update({"x_scale": kf, "y_scale": kf})
    return el


def label_top(a, body, t, dur, track=12):
    """Spec label moved to the top-left (clear of YouTube's play bar) and set larger."""
    size = "3.6vh" if a["unit"] == "vh" else "4.8vw"
    return text("LabelTop", track, body.replace("<nbsp>", NBSP), "Inter", 500, size, CREAM,
                a["ml"], "8%", "70%", ya="0%", tracking="1%", leading="125%", t=t, dur=dur)


def end_card_v2(a, t, dur, url=None, track=20):
    """Logo lockup alone, optically centred; optional URL set as a larger, quieter line."""
    logo_w = "34%" if a["w"] > a["h"] else "70%"
    els = [{"type": "image", "name": "End-logo", "track": track, "time": round(t, 3), "duration": round(dur, 3),
            "source": LOGO_DARK, "width": logo_w, "height": "16%", "fit": "contain", "x": "50%", "y": "49%",
            "x_scale": [{"time": 0, "value": "98%"}, {"time": round(dur, 3), "value": "100%", "easing": "cubic-out"}],
            "y_scale": [{"time": 0, "value": "98%"}, {"time": round(dur, 3), "value": "100%", "easing": "cubic-out"}],
            "opacity": [{"time": 0, "value": "0%"}, {"time": 0.9, "value": "100%", "easing": "cubic-out"},
                        {"time": round(dur - 0.6, 3), "value": "100%"}, {"time": round(dur, 3), "value": "0%"}]}]
    if url:
        size = "2.6vh" if a["unit"] == "vh" else "4vw"
        els.append({"type": "text", "name": "End-url", "track": track + 2, "time": round(t + 0.6, 3), "duration": round(dur - 0.6, 3),
                    "text": url, "font_family": "Inter", "font_weight": "400", "font_size": size,
                    "letter_spacing": "6%", "fill_color": CREAM70, "x": "50%", "y": "86%", "width": "86%",
                    "x_alignment": "50%", "y_anchor": "50%"})
    return els
