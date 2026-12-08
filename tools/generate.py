#!/usr/bin/env python3
"""sites.json -> <klasör>/index.html. Taban: marjinal/index.html (CONFIG dışı kısım + palet değişimi)."""
import json, re, sys, pathlib
from urllib.parse import quote_plus
ROOT = pathlib.Path(__file__).resolve().parent.parent
base = (ROOT/"marjinal/index.html").read_text(encoding="utf-8")
head, tail = base.split("</script>", 1)   # CONFIG scripti | kalan
def rgb(h): h=h.lstrip("#"); return [int(h[i:i+2],16) for i in (0,2,4)]
def mix(a,b,t): return "#%02x%02x%02x" % tuple(round(x*(1-t)+y*t) for x,y in zip(rgb(a),rgb(b)))
def rgba(h,a): r,g,b=rgb(h); return f"rgba({r},{g},{b},{a})"

def config(s):
    n=s["name"]; city=s["addr"].rsplit(",",1)[1].strip()
    q=quote_plus(f'{n} {city.split("/")[0]}')
    def hr(): return {"open":s["open"],"close":s["close"]}
    h,m=map(int,s["close"].split(":")); t=h*60+m-30; last=f"{t//60:02d}:{t%60:02d}"
    ph="".join(c for c in s["phone"] if c.isdigit() or c=="+")
    hours="{\n    0: null,\n"+",\n".join(f'    {d}: {{ open: "{s["open"]}", close: "{s.get("close_sat",s["close"]) if d==6 else s["close"]}" }}' for d in range(1,7))+"\n  }"
    c=head[head.index("const CONFIG = {"):]
    c=re.sub(r'name: "[^"]*"',f'name: {json.dumps(n,ensure_ascii=False)}',c,1)
    c=re.sub(r'city: \{[^\n]*\},',f'city: {{ tr: "{city}", en: "{city}" }},',c,1)
    c=re.sub(r'slogan: \{.*?\n  \},',f'slogan: {{\n    tr: {json.dumps(s["slogan"][0],ensure_ascii=False)},\n    en: {json.dumps(s["slogan"][1],ensure_ascii=False)}\n  }},',c,1,flags=re.S)
    c=re.sub(r'demoBanner: \{.*?\n  \},',f'demoBanner: {{\n    tr: {json.dumps(f"DEMO · Bu site {n} işletmesine sunulmak üzere hazırlanmış bir önizlemedir.",ensure_ascii=False)},\n    en: {json.dumps(f"DEMO · This site is a preview prepared to be presented to {n}.",ensure_ascii=False)}\n  }},',c,1,flags=re.S)
    c=re.sub(r'address: "[^"]*"',f'address: {json.dumps(s["addr"],ensure_ascii=False)}',c,1)
    c=re.sub(r'phone: "[^"]*"',f'phone: "{ph}"',c,1)
    c=re.sub(r'phoneDisplay: "[^"]*"',f'phoneDisplay: "{s["phone"]}"',c,1)
    c=re.sub(r'whatsapp: "[^"]*"',f'whatsapp: "{ph.lstrip("+")}"',c,1)
    c=re.sub(r'mapUrl: "[^"]*"',f'mapUrl: "https://www.google.com/maps/search/?api=1&query={q}&query_place_id={s["pid"]}"',c,1)
    c=re.sub(r'hours: \{.*?\n  \},',lambda _:f'hours: {hours},',c,1,flags=re.S)
    c=re.sub(r'slots: \{[^}]*\}',f'slots: {{ first: "{s["open"]}", last: "{last}", stepMinutes: 30 }}',c,1)
    c=c.replace("Marjinal Erkek Kuaförü",n)
    return head[:head.index("const CONFIG = {")]+c

def palette(s):
    p=s["pal"]; L=s.get("light"); bg,ac,a2,tx,ink,mu=(p[k] for k in("bg","accent","accent2","text","ink","muted"))
    card=mix(bg,"#ffffff",.6) if L else mix(bg,ac,.10)
    d={ "#0f1d17":bg, "#14271f":mix(bg,ac,.06), "#1a3027":card, "#2d4d3e":mix(bg,ac,.28 if not L else .35),
        "#c5a059":ac, "#e9d28f":a2, "#eef0e6":tx, "#a3b3a6":mu,
        "#1c3a2c":mix(bg,ac,.14), "#234536":mix(bg,ac,.3), "#0b1611":mix(bg,ac,.1) if L else mix(bg,"#000000",.3),
        "#5d5a35":mix(bg,ac,.45), "#1f3a2e":mix(bg,ac,.16), "#1d3a2c":mix(bg,ac,.14), "#6f8a78":mix(bg,tx,.45),
        "rgba(15,29,23,.92)":rgba(bg,.92), "rgba(197,160,89,":rgba(ac,"")[:-1] }
    return d

def build(s):
    t=tail; p=s["pal"]
    # ink / input arka planı: aynı #0f1d17 değeri; açık temada input beyaz
    d=palette(s)
    ink=p["ink"]; t=t.replace("--ink:#0f1d17",f"--ink:{ink}")
    t=t.replace("background:#0f1d17;color:var(--text);border:1px solid",f"background:{'#ffffff' if s.get('light') else p['bg']};color:var(--text);border:1px solid")
    for k in ["rgba(15,29,23,.92)","rgba(197,160,89,"]+[k for k in d if k.startswith("#")]:
        t=t.replace(k,d[k]) if not k.startswith("rgba(1") or True else t
        t=t.replace(k.lstrip("#"),d[k].lstrip("#")) if k.startswith("#") else t
    if s.get("light"): t=t.replace("#ff9d8f","#c0392b").replace("rgba(0,0,0,.7)","rgba(20,20,20,.55)")
    return config(s)+"</script>"+t

for s in json.loads((ROOT/"tools/sites.json").read_text(encoding="utf-8")):
    out=ROOT/s["dir"]; out.mkdir(exist_ok=True)
    (out/"index.html").write_text(build(s),encoding="utf-8"); print("OK",s["dir"])
