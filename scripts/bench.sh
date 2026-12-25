#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
api=${1:?spring express laravel}
users=${2:?10 50 100 200}
case "$api" in
  spring) port=${SPRING_PORT:-8080} ;;
  express) port=${EXPRESS_PORT:-3000} ;;
  laravel) port=${LARAVEL_PORT:-8000} ;;
  *) exit 2 ;;
esac
case "$users" in
  10) ramp=5; duration=60 ;;
  50) ramp=10; duration=120 ;;
  100) ramp=20; duration=120 ;;
  200) ramp=30; duration=120 ;;
  *) exit 2 ;;
esac
base="http://127.0.0.1:$port/api/products"
dir="results/$api-$users"
mkdir -p "$dir"
docker compose up -d --build "$api"
curl -fsS --retry 45 --retry-all-errors --retry-delay 2 "$base" >/dev/null
docker inspect -f '{{.HostConfig.NanoCpus}} {{.HostConfig.Memory}}' "${api}_app" > "$dir/limits.txt"
grep -qx '500000000 536870912' "$dir/limits.txt"
for mode in GET WRITE; do
  out="$dir/$mode"
  mkdir -p "$out"
  ./scripts/reset_db.sh
  curl -fsS "$base" > "$out/initial.json"
  python3 scripts/check.py "$base" "$out/initial.json"
  # Préchauffage borné et identique avant la mesure.
  for i in {1..30}; do curl -fsS "$base" >/dev/null; done
  ./scripts/reset_db.sh
  printf 'epoch;container;cpu;memory;network;disk\n' > "$out/stats.csv"
  start=$(date -u +%FT%TZ)
  (
    while true; do
      docker stats --no-stream --format '{{.Name}};{{.CPUPerc}};{{.MemUsage}};{{.NetIO}};{{.BlockIO}}' "${api}_app" mysql_lab |
        awk -v t="$(date +%s)" '{print t";"$0}' >> "$out/stats.csv"
      sleep 2
    done
  ) &
  monitor=$!
  trap 'kill "$monitor" 2>/dev/null || true' EXIT
  jmeter -n -t jmeter/testplan.jmx -Jport="$port" -Jusers="$users" -Jmode="$mode" \
    -Jramp="$ramp" -Jduration="$duration" -Jjmeter.save.saveservice.output_format=csv \
    -l "$out/results.jtl" -j "$out/jmeter.log"
  kill "$monitor" 2>/dev/null || true
  wait "$monitor" 2>/dev/null || true
  trap - EXIT
  docker logs --since "$start" --tail 200 "${api}_app" > "$out/app.log" 2>&1
  docker logs --since "$start" --tail 100 mysql_lab > "$out/mysql.log" 2>&1
  python3 scripts/summarize.py "$out" "$api" "$users" "$mode" "$ramp" "$duration"
  jmeter -g "$out/results.jtl" -o "$out/dashboard" -j "$out/export.log"
  gzip "$out/results.jtl"
done
./scripts/reset_db.sh
