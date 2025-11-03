import argparse
"""Scaffold a minimal app skeleton (app/index.html)."""
from pathlib import Path

TEMPLATE_INDEX = """<!doctype html>
<html>
  <head>
    <meta charset=\"utf-8\" />
    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
    <title>Hello World</title>
    <style>
      body { font-family: system-ui, sans-serif; margin: 2rem; }
    </style>
  </head>
  <body>
    <h1>Hello, World</h1>
    <p>Scaffolded app. Replace with your implementation.</p>
  </body>
</html>
"""

def main():
    parser = argparse.ArgumentParser(description="Scaffold a minimal app skeleton")
    parser.add_argument("target", help="Directory to create app skeleton in (e.g., ./my-app)")
    args = parser.parse_args()

    root = Path(args.target)
    (root / "app").mkdir(parents=True, exist_ok=True)
    index = root / "app" / "index.html"
    if not index.exists():
        index.write_text(TEMPLATE_INDEX, encoding="utf-8")
        print(f"Created {index}")
    else:
        print(f"Exists {index}")

if __name__ == "__main__":
    main()
"""
Scaffold a minimal app skeleton.

Creates `app/index.html` with a simple Hello World page under the target
directory. Usage: `python tools/scaffold_app.py <target>`
"""
