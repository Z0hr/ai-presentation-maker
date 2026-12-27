"""Check V5 project records. This checks structure and references, not visual quality."""
import argparse
import json
from pathlib import Path

KINDS = ("brief", "design-system", "storyboard", "motion-plan", "assets", "verification")
FIELD_STATES = {"provided", "inferred", "delegated", "low-impact missing", "high-impact missing", "contradictory", "inaccessible"}
GATE_STATES = {"passed", "failed", "pending", "not applicable"}

def validate(records, release=False):
    errors = []
    for name, record in records.items():
        if name not in KINDS or not isinstance(record, dict) or record.get("schema_version") != 1:
            errors.append(f"{name}: expected an object with schema_version 1")
    if errors:
        return errors
    def rows(name, field):
        value = records.get(name, {}).get(field, [])
        if not isinstance(value, list) or any(not isinstance(r, dict) for r in value):
            errors.append(f"{name}.{field}: expected a list of objects")
            return []
        return value
    def ids(name, field):
        result = set()
        for row in rows(name, field):
            ident = row.get("id")
            if not isinstance(ident, str) or not ident or ident in result:
                errors.append(f"{name}.{field}: missing or duplicate id")
            else:
                result.add(ident)
        return result
    if "design-system" in records:
        import re
        from design_studio import BORDERS, PALETTES, TYPE, GEOMETRY, contrast
        design = records["design-system"]
        selected = design.get("selected")
        colors = design.get("colors")
        controls = design.get("controls")
        if not all(isinstance(v, dict) for v in (selected, colors, controls)):
            errors.append("design-system: expected the exported studio receipt")
        else:
            for role, prefix, start, end in (("border","B",0,len(BORDERS)), ("palette","C",0,len(PALETTES)),
                                            ("type","T",1,len(TYPE)), ("geometry","G",1,len(GEOMETRY)+3)):
                if selected.get(role) not in [f"{prefix}{i:02}" for i in range(start,end+1)]:
                    errors.append(f"design-system: invalid or conflicting {role}")
            values = [colors.get(k) for k in ("base","surface","text","accent")]
            if not all(isinstance(c,str) and re.fullmatch("#[a-fA-F0-9]{6}",c) for c in values):
                errors.append("design-system: invalid colors")
            else:
                if min(contrast(values[2],c) for c in values[:2]) < 4.5 or contrast(values[3],values[1]) < 3:
                    errors.append("design-system: inadequate text or chart contrast")
                for i,palette in enumerate(PALETTES,1):
                    if selected.get("palette")==f"C{i:02}" and [v.lower() for v in values]!=list(palette[1:]):
                        errors.append("design-system: palette conflicts with colors")
            for key in ("complexity","motion","media","depth"):
                if type(controls.get(key)) is not int or not 1 <= controls[key] <= 5:
                    errors.append(f"design-system: invalid {key}")
            if not isinstance(design.get("resolved"),dict) or not design["resolved"].get("heading"):
                errors.append("design-system: missing resolved typography")
    for field in rows("brief", "fields"):
        if field.get("status") not in FIELD_STATES or not field.get("source") or not field.get("decision"):
            errors.append("brief.fields: status, source and decision required")
        if release and field.get("status") in {"high-impact missing", "contradictory", "inaccessible"}:
            errors.append("brief: unresolved consequential field")
    slides = ids("storyboard", "slides")
    assets = ids("assets", "assets")
    for slide in rows("storyboard", "slides"):
        links = slide.get("asset_ids", [])
        if not isinstance(links,list) or any(not isinstance(x,str) for x in links):
            errors.append("storyboard: malformed asset_ids")
            continue
        for asset in links:
            if asset not in assets:
                errors.append(f"storyboard: unknown asset {asset}")
    for edge in rows("motion-plan", "edges"):
        if edge.get("from") not in slides or edge.get("to") not in slides:
            errors.append("motion-plan: unknown slide endpoint")
        if not edge.get("fallback") or not edge.get("trigger"):
            errors.append("motion-plan: fallback and trigger required")
    for a in rows("assets", "assets"):
        if not a.get("source") or not a.get("rights"):
            errors.append("assets: source and rights status required")
        if release and a.get("rights") not in {"authorized", "licensed", "original", "public domain"}:
            errors.append("assets: permissions unresolved")
    gates = rows("verification", "gates")
    for g in gates:
        if g.get("status") not in GATE_STATES or not g.get("reason"):
            errors.append("verification: invalid status or missing reason")
        if g.get("status") == "passed" and (not g.get("evidence") or not g.get("environment")):
            errors.append("verification: pass requires evidence and environment")
        if release and g.get("required", True) and g.get("status") not in {"passed", "not applicable"}:
            errors.append("verification: required gate unresolved")
    if release:
        for name in KINDS:
            if name not in records:
                errors.append(f"release: missing {name}")
        if not slides or not rows("brief","fields"):
            errors.append("release: brief fields and slides required")
        required = records.get("brief",{}).get("required_gates")
        if not isinstance(required,list) or not required or not all(isinstance(k,str) and k for k in required):
            errors.append("release: declare required_gates in brief")
        else:
            for key in required:
                matches = [g for g in gates if g.get("id")==key]
                if len(matches)!=1 or matches[0].get("status")!="passed":
                    errors.append(f"release: missing, duplicate or unpassed gate {key}")
        if not gates:
            errors.append("release: no verification gates")
    return errors

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory", type=Path)
    p.add_argument("--release", action="store_true")
    a = p.parse_args()
    if not a.directory.is_dir():
        p.error("Expected a record directory")
    try:
        records = {n: json.loads((a.directory/(n+".json")).read_text()) for n in KINDS if (a.directory/(n+".json")).is_file()}
    except (OSError, ValueError) as e:
        p.error(str(e))
    errors = validate(records, a.release)
    if not records:
        errors.append("No project records found")
    print(json.dumps({"structural_pass": not errors, "errors": errors}, indent=2))
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
