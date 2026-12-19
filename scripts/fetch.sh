#!/bin/sh
# Download Eurostat table yth_demo_030 (estimated average age of young people leaving the parental household) as
# SDMX-CSV into archive/raw/ (not committed).
set -eu
cd "$(dirname "$0")/.."
mkdir -p archive/raw
curl -sSf -A "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)" \
  -o archive/raw/yth_demo_030.csv "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/yth_demo_030?format=SDMX-CSV"
