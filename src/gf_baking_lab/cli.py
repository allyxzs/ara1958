"""CLI: demo | blend <file.json> | grafico [path] | serve | --version."""
import sys

from .core import demo_json, run_json
from .grafico import grafico_svg
from .server import serve

USAGE = "usage: ara1958 demo|blend <file.json>|grafico [path]|serve|--version [--lang en|pt|es]"


def main(argv=None):
    raw = list(sys.argv[1:] if argv is None else argv)
    args = []
    i = 0
    while i < len(raw):
        if raw[i] == "--lang":
            if i + 1 >= len(raw) or raw[i + 1] not in ("en", "pt", "es"):
                print("error: --lang must be en|pt|es", file=sys.stderr)
                return 2
            i += 2
        else:
            args.append(raw[i])
            i += 1
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1958 1.0.0")
        elif cmd == "demo":
            print(demo_json())
        elif cmd == "blend":
            if len(args) < 2:
                print("usage: ara1958 blend <file.json>", file=sys.stderr)
                return 2
            with open(args[1], encoding="utf-8") as f:
                print(run_json(f.read()))
        elif cmd == "grafico":
            path = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(grafico_svg())
            print(path)
        elif cmd == "serve":
            serve()
        else:
            print(USAGE, file=sys.stderr)
            return 2
    except (ValueError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0
