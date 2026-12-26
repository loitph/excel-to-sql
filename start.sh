#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

usage() {
  cat <<'EOF'
Usage: ./start.sh [option]

  (no option)       build the image again, then start. Use this after you change the code.
  -s, --skip-build  start with the image from last time, which is faster.
                    New Excel files in data/input do not need a build.
  -h, --help        show this help
EOF
}

build=true
for option in "$@"; do
  case "$option" in
    -s|--skip-build) build=false ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $option" >&2; usage >&2; exit 1 ;;
  esac
done

if ! docker info >/dev/null 2>&1; then
  echo "Docker is not running. Start Docker Desktop, then run ./start.sh again." >&2
  exit 1
fi

[ -f .env ] || cp .env.example .env

echo "==> When the app is ready, open http://localhost:8501"
if $build; then
  echo "==> Building the image, then starting"
  exec docker compose up --build
else
  echo "==> Starting without a build (Docker still builds once if there is no image yet)"
  exec docker compose up
fi
