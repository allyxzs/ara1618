import argparse, json, sys
from .core import DEMO, analyze, chart_svg
from .server import serve

TITLES = {"en": "ARA 1618 — Heat Transfer Notebook (demo, 2026-12-18)", "pt": "ARA 1618 — Caderno de Transferência de Calor (demo, 2026-12-18)", "es": "ARA 1618 — Cuaderno de Transferencia de Calor (demo, 2026-12-18)"}
LABELS = {"en": {"m1": "Conduction", "m2": "Convection", "m3": "Radiation", "m4": "Total", "r1": "Conduction share", "r2": "Convection share", "r3": "Radiation share", "r4": "Dominant path", "r5": "Heat flux", "conduction": "conduction", "convection": "convection", "radiation": "radiation"}, "pt": {"m1": "Condução", "m2": "Convecção", "m3": "Radiação", "m4": "Total", "r1": "Fatia da condução", "r2": "Fatia da convecção", "r3": "Fatia da radiação", "r4": "Caminho dominante", "r5": "Fluxo de calor", "conduction": "condução", "convection": "convecção", "radiation": "radiação"}, "es": {"m1": "Conducción", "m2": "Convección", "m3": "Radiación", "m4": "Total", "r1": "Parte de conducción", "r2": "Parte de convección", "r3": "Parte de radiación", "r4": "Camino dominante", "r5": "Flujo de calor", "conduction": "conducción", "convection": "convección", "radiation": "radiación"}}

def show(summary, lang="en"):
    labels = LABELS.get(lang, LABELS["en"])
    print(TITLES.get(lang, TITLES["en"]))
    for m in summary["metrics"]:
        print(f"- {labels.get(m['id'], m['id']):<28} {m['value']} {m['unit']}")
    for r in summary["rows"]:
        value = labels.get(r["value_key"], r["value"]) if r.get("value_key") else r["value"]
        note = labels.get(r["note_id"], "") if r.get("note_id") else ""
        print(f"  {labels.get(r['id'], r['id']):<28} {value} {r['unit']}" + (f" — {note}" if note else ""))

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1618 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1618")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "analyze", "analisar", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            show(analyze(DEMO), a.lang); return 0
        if a.cmd in ("analyze", "analisar"):
            if not a.arg:
                print("usage: ara1618 analyze exemplo/parede.json", file=sys.stderr); return 2
            with open(a.arg, encoding="utf-8") as f:
                show(analyze(json.load(f)), a.lang)
            return 0
        if a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg())
            print("wrote", out); return 0
        if a.cmd == "serve":
            serve(); return 0
    except (ValueError, OSError) as e:
        print("error:", e, file=sys.stderr); return 1
    return 2
