#!/usr/bin/env python3
"""
Align CMA/OCP timestamps across OULD publication ABoxes (ould:Update).

Historisches Migrationswerkzeug fuer den Vollkopien-Stand der Serie
(eine Datei OULD_OCCP_S*.ttl je Stufe). Nach der Delta-Umstellung
(SERIES.csv und ABOX/series/deltas/) nicht mehr direkt anwendbar.

Rules:
1. Per update: time:inXSDDateTime (CMA) is 1–7 days after the construction time of the *same* update
   (ocp:hasActualTime; previously only hasEstimatedTime, promoted to hasActualTime when set).
2. With predecessor P via ould:hasPredecessor: CMA(S) is 14–42 days after CMA(P); ocp:hasActualTime(S) is
   14–42 days after ocp:hasActualTime(P) (same band along the OCP chain).
3. Root updates (no predecessor): OCP taken from the graph; CMA in [OCP+1d, OCP+7d].

For successors, an OCP gap in [14, 42] days is chosen so the intersection
[successor CMA band] ∩ [CMA chain constraint] is non-empty (iterate candidate gaps).

LinkedData: hasChronologyEntry + prov:generatedAtTime 1–7 days before CMA of the introducing update.

Usage:
  python migrate_ould_series_cma.py              # all OULD_OCCP_S*.ttl
  python migrate_ould_series_cma.py --only-s14   # cumulative ABox only (S14)
"""
from __future__ import annotations

import argparse
import hashlib
import sys
from datetime import timedelta
from pathlib import Path

from rdflib import Graph, Literal, Namespace, RDF, XSD

OULD = Namespace("https://w3id.org/cmod/ould#")
OCP = Namespace("https://w3id.org/cmod/ocp#")
TIME = Namespace("http://www.w3.org/2006/time#")
PROV = Namespace("http://www.w3.org/ns/prov#")
EX = Namespace("http://example.org/example#")

LD_INTRO_UPDATE = {
    EX.floor_material_pdf: EX.ue_floor_ld_2025_01_08,
    EX.floor_material_pdf_v2: EX.ue_floor_ld_2025_01_12,
    EX.floor_material_online: EX.ue_floor_online_2025_01_16,
    EX.slab_left_drawing_pdf: EX.ue_slab_left_ld_2025_01_08,
    EX.slab_left_drawing_pdf_v2a: EX.ue_slab_left_ld_2025_01_09_alt,
    EX.slab_left_drawing_pdf_v3: EX.ue_slab_left_ld_2025_01_15,
    EX.slab_left_drawing_online: EX.ue_slab_left_online_2025_01_16,
    EX.slab_right_manufacturer_pdf: EX.ue_slab_right_ld_2025_01_08,
    EX.slab_right_manufacturer_online: EX.ue_slab_right_online_2025_01_16,
}


def stable_u32(s: str) -> int:
    h = hashlib.sha256(s.encode("utf-8")).hexdigest()[:8]
    return int(h, 16)


def pick_in_interval(low, high, key: str):
    if low > high:
        return low
    span_sec = int((high - low).total_seconds())
    if span_sec <= 0:
        return low
    off = stable_u32(key) % (span_sec + 1)
    return low + timedelta(seconds=off)


def get_ocp_dt(g: Graph, u) -> object | None:
    for p in (OCP.hasActualTime, OCP.hasEstimatedTime):
        for o in g.objects(u, p):
            if isinstance(o, Literal) and o.datatype == XSD.dateTime:
                return o.toPython()
    return None


def days_between(a, b) -> float:
    return (b - a).total_seconds() / 86400.0


def clear_update_ocp(g: Graph, u) -> None:
    g.remove((u, OCP.hasActualTime, None))
    g.remove((u, OCP.hasEstimatedTime, None))


def set_update_ocp_actual(g: Graph, u, dt) -> None:
    clear_update_ocp(g, u)
    g.add((u, OCP.hasActualTime, Literal(dt, datatype=XSD.dateTime)))


def find_ocp_gap_order(u) -> list[int]:
    """14..42 days: hash-based first, then remaining values."""
    first = 14 + (stable_u32(str(u) + ":ocp_gap") % 29)
    if first < 14 or first > 42:
        first = 14
    rest = [d for d in range(14, 43) if d != first]
    return [first] + rest


def migrate_graph(g: Graph) -> None:
    updates = set(g.subjects(RDF.type, OULD.Update))
    pred: dict = {}
    for u in updates:
        ps = [x for x in g.objects(u, OULD.hasPredecessor)]
        pred[u] = ps[0] if ps else None

    visited: set = set()
    order: list = []

    def visit(u) -> None:
        if u in visited:
            return
        p = pred.get(u)
        if p and p in updates:
            visit(p)
        visited.add(u)
        order.append(u)

    for u in sorted(updates, key=str):
        visit(u)

    ocp_final: dict = {}
    cma: dict = {}

    for u in order:
        p = pred.get(u)
        if p is None or p not in updates:
            anchor = get_ocp_dt(g, u)
            if anchor is None:
                raise ValueError(f"Update without OCP time: {u}")
            ocp_final[u] = anchor
            band_lo = anchor + timedelta(days=1)
            band_hi = anchor + timedelta(days=7)
            cma[u] = pick_in_interval(band_lo, band_hi, str(u) + ":cma_root")
            continue

        ocp_p = ocp_final[p]
        cma_p = cma[p]
        chosen_ocp = None
        chosen_cma = None
        for gap_days in find_ocp_gap_order(u):
            ocp_new = ocp_p + timedelta(days=gap_days)
            band_lo = ocp_new + timedelta(days=1)
            band_hi = ocp_new + timedelta(days=7)
            chain_lo = cma_p + timedelta(days=14)
            chain_hi = cma_p + timedelta(days=42)
            low = max(band_lo, chain_lo)
            high = min(band_hi, chain_hi)
            if low <= high:
                chosen_ocp = ocp_new
                chosen_cma = pick_in_interval(low, high, str(u) + ":cma_succ")
                break
        if chosen_ocp is None or chosen_cma is None:
            raise ValueError(f"No valid OCP/CMA for successor {u} (predecessor {p}).")

        set_update_ocp_actual(g, u, chosen_ocp)
        ocp_final[u] = chosen_ocp
        cma[u] = chosen_cma

    for u in updates:
        g.remove((u, TIME.inXSDDateTime, None))
    for u, dt in cma.items():
        g.add((u, TIME.inXSDDateTime, Literal(dt, datatype=XSD.dateTime)))

    linked = set(g.subjects(RDF.type, OULD.LinkedData))
    for ld in linked:
        intro = LD_INTRO_UPDATE.get(ld)
        if intro is None:
            continue
        if intro not in updates:
            continue
        g.remove((ld, OULD.hasChronologyEntry, None))
        g.add((ld, OULD.hasChronologyEntry, intro))
        cma_dt = cma[intro]
        gap_days = 1 + (stable_u32(str(ld) + str(intro)) % 7)
        gen = cma_dt - timedelta(days=gap_days)
        if gen >= cma_dt:
            gen = cma_dt - timedelta(seconds=1)
        g.remove((ld, PROV.generatedAtTime, None))
        g.add((ld, PROV.generatedAtTime, Literal(gen, datatype=XSD.dateTime)))


def verify_update_timestamps(g: Graph) -> tuple[bool, list[str]]:
    """Check OULD update times after migration (consistency only)."""
    updates = set(g.subjects(RDF.type, OULD.Update))
    pred: dict = {}
    for u in updates:
        ps = [x for x in g.objects(u, OULD.hasPredecessor)]
        pred[u] = ps[0] if ps else None
    errs: list[str] = []
    for u in updates:
        ocp = None
        for p in (OCP.hasActualTime, OCP.hasEstimatedTime):
            for o in g.objects(u, p):
                if isinstance(o, Literal) and o.datatype == XSD.dateTime:
                    ocp = o.toPython()
                    break
            if ocp:
                break
        cma_lit = None
        for o in g.objects(u, TIME.inXSDDateTime):
            if isinstance(o, Literal) and o.datatype == XSD.dateTime:
                cma_lit = o.toPython()
                break
        if ocp is None or cma_lit is None:
            errs.append(f"{u}: missing OCP or CMA")
            continue
        d = days_between(ocp, cma_lit)
        if d < 1.0 - 1e-6 or d > 7.0 + 1e-6:
            errs.append(f"{u}: CMA–OCP gap {d:.3f} d, expected 1..7")
        pr = pred.get(u)
        if pr and pr in updates:
            ocp_p = None
            for p in (OCP.hasActualTime, OCP.hasEstimatedTime):
                for o in g.objects(pr, p):
                    if isinstance(o, Literal) and o.datatype == XSD.dateTime:
                        ocp_p = o.toPython()
                        break
                if ocp_p:
                    break
            cma_p = None
            for o in g.objects(pr, TIME.inXSDDateTime):
                if isinstance(o, Literal) and o.datatype == XSD.dateTime:
                    cma_p = o.toPython()
                    break
            if ocp_p and cma_p:
                d_ocp = days_between(ocp_p, ocp)
                d_cma = days_between(cma_p, cma_lit)
                if d_ocp < 14.0 - 1e-6 or d_ocp > 42.0 + 1e-6:
                    errs.append(f"{u}: OCP gap to predecessor {d_ocp:.3f} d, expected 14..42")
                if d_cma < 14.0 - 1e-6 or d_cma > 42.0 + 1e-6:
                    errs.append(f"{u}: CMA gap to predecessor {d_cma:.3f} d, expected 14..42")
    return (len(errs) == 0, errs)


def bind_prefixes(g: Graph) -> None:
    g.bind("ould", OULD)
    g.bind("ocp", OCP)
    g.bind("occp", Namespace("https://w3id.org/cmod/occp#"))
    g.bind("time", TIME)
    g.bind("prov", PROV)
    g.bind("xsd", XSD)
    g.bind("ex", EX)
    g.bind("dct", Namespace("http://purl.org/dc/terms/"))


def migrate_file(path: Path) -> None:
    g = Graph()
    g.parse(data=path.read_text(encoding="utf-8"), format="turtle")
    migrate_graph(g)
    bind_prefixes(g)
    header = (
        "# OULD publication series — dual chronology: per Update CMA 1–7d after OCP; along hasPredecessor "
        "both CMA and OCP step 14–42d. LinkedData: hasChronologyEntry; prov:generatedAtTime 1–7d before CMA.\n"
    )
    body = g.serialize(format="turtle")
    if isinstance(body, bytes):
        body = body.decode("utf-8")
    # Zeitliterale in UTC mit Z schreiben (rdflib schreibt sonst +00:00), Runde 4
    pkg = Path(__file__).resolve().parents[1]
    shared_root = pkg if (pkg / "_shared" / "turtle_utc.py").is_file() else pkg.parent
    sys.path.insert(0, str(shared_root))
    from _shared.turtle_utc import utc_z
    path.write_text(header + "\n" + utc_z(body), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="OULD series: align CMA/OCP timestamps")
    parser.add_argument(
        "--only-s14",
        action="store_true",
        help="Only OULD_OCCP_S12_Inverses_DataLocation.ttl",
    )
    parser.add_argument(
        "--only-s15",
        action="store_true",
        help="Deprecated: alias for --only-s14",
    )
    args = parser.parse_args()

    series_dir = Path(__file__).resolve().parent / "series"
    if args.only_s14 or args.only_s15:
        paths = [series_dir / "OULD_OCCP_S12_Inverses_DataLocation.ttl"]
        for p in paths:
            if not p.exists():
                print(f"ERROR: {p} not found", file=sys.stderr)
                return 1
            print("migrate", p.name)
            migrate_file(p)
            g2 = Graph()
            g2.parse(data=p.read_text(encoding="utf-8"), format="turtle")
            ok, errs = verify_update_timestamps(g2)
            if ok:
                print("  Timestamp check: all updates OK (CMA–OCP 1–7d; chain 14–42d).")
            else:
                print("  Timestamp check: deviations:")
                for e in errs[:25]:
                    print("   ", e)
                if len(errs) > 25:
                    print(f"    ... and {len(errs) - 25} more")
                return 1
        print("done.")
        return 0

    for p in sorted(series_dir.glob("OULD_OCCP_S*.ttl")):
        print("migrate", p.name)
        migrate_file(p)
    print("done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
