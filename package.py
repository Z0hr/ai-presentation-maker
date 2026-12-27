"""Build the two upload artifacts from the shared plugin source."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parent
PLUGIN = ROOT / "plugins" / "presentation-design"
SKILL = PLUGIN / "skills" / "presentation-design"


def pack(output, paths):
    with ZipFile(output, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for path, name in sorted(paths, key=lambda item: item[1]):
            info = ZipInfo(name)
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED)


def main():
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    files = [path for path in SKILL.rglob("*") if path.is_file() and "__pycache__" not in path.parts and "tests" not in path.relative_to(SKILL).parts and path.suffix != ".pyc"]
    pack(
        dist / "presentation-design-claude-skill.zip",
        [(path, path.relative_to(SKILL.parent).as_posix()) for path in files],
    )
    pack(
        dist / "presentation-design-chatgpt-plugin.zip",
        [(PLUGIN / "plugin.json", "plugin.json")]
        + [(path, path.relative_to(PLUGIN).as_posix()) for path in files],
    )


if __name__ == "__main__":
    main()
