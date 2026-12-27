"""Inspect native PowerPoint transition/timing presence and top-level shape order.
Structural evidence only; use the target player to verify actual motion and visibility.
"""
import argparse
import json
import re
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"

def inspect(path):
    result = []
    with ZipFile(path) as z:
        names = sorted((n for n in z.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)),
                       key=lambda n: int(re.search(r"slide(\d+)\.xml",n)[1]))
        for name in names:
            root = ET.fromstring(z.read(name))
            shapes = []
            tree = root.find(f"{P}cSld/{P}spTree")
            if tree is not None:
                for shape in tree:
                    if shape.tag.rsplit("}",1)[-1] not in {"sp","pic","graphicFrame","grpSp","cxnSp"}:
                        continue
                    props = shape.find(f".//{P}cNvPr")
                    tr = shape.find(f".//{A}xfrm")
                    bounds = None
                    if tr is not None:
                        off, ext = tr.find(f"{A}off"), tr.find(f"{A}ext")
                        if off is not None and ext is not None:
                            bounds = [off.get("x"),off.get("y"),ext.get("cx"),ext.get("cy")]
                    shapes.append({"name":props.get("name") if props is not None else None,
                                   "id":props.get("id") if props is not None else None,
                                   "bounds": bounds,
                                   "text":"".join(t.text or "" for t in shape.iter(A+"t"))})
            transition = root.find(".//"+P+"transition")
            result.append({"slide":name,"native_transition_present":transition is not None,
                           "transition_xml":ET.tostring(transition,encoding="unicode") if transition is not None else None,
                           "native_timing_present":root.find(".//"+P+"timing") is not None,
                           "shapes_back_to_front":shapes})
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file",type=Path)
    args=p.parse_args()
    print(json.dumps(inspect(args.file),indent=2))

if __name__=="__main__":
    main()
