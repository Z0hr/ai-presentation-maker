"""Measure native crop detail at maximum displayed size; does not assess sharpness or rights."""
import argparse
import json
import math

def assess(source, crop, placed, zoom=1):
    if any(not math.isfinite(v) or v <= 0 for v in (*source, *crop, *placed, zoom)):
        raise ValueError("Dimensions and zoom must be finite positive numbers")
    if crop[0] > source[0] or crop[1] > source[1] or zoom < 1:
        raise ValueError("Crop exceeds native source or zoom is below 1")
    effective = [v / zoom for v in crop]
    scale = [p / e for p, e in zip(placed, effective)]
    return {"source": list(source), "crop": list(crop), "placed": list(placed),
            "zoom": zoom, "effective": effective, "linear_upscale": scale,
            "native_detail_sufficient": max(scale) <= 1}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("source", "crop", "placed"):
        p.add_argument("--" + name, nargs=2, type=float, required=True)
    p.add_argument("--zoom", type=float, default=1)
    a = p.parse_args()
    try:
        result = assess(a.source, a.crop, a.placed, a.zoom)
    except ValueError as e:
        p.error(str(e))
    print(json.dumps(result, indent=2))
    return 0 if result["native_detail_sufficient"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
