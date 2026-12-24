#!/usr/bin/env bash
# -----------------------------------------------------------------------------
# Validate and package warehouse_vr_interaction inside the Ubuntu 24 image.
#
# Run through the `docker run` command in .docker/02_how_to_build_app.md.
#
# Outputs:
#   build/ubuntu24/warehouse_vr_interaction-ubuntu24.tar.gz
# -----------------------------------------------------------------------------
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd -- "${SCRIPT_DIR}/.." && pwd)"
SRC_DIR="${REPO_ROOT}/Autonomous-Warehouse-Simulation/loading_dock_warehouse"
BUILD_DIR="${REPO_ROOT}/build/ubuntu24"
ARCHIVE="${BUILD_DIR}/warehouse_vr_interaction-ubuntu24.tar.gz"

if [[ ! -f /opt/ros/jazzy/setup.bash ]]; then
    echo "ERROR: /opt/ros/jazzy/setup.bash not found. Run inside the builder image." >&2
    exit 1
fi

# Clear only before sourcing ROS; setup.bash adds ROS Python packages to
# PYTHONPATH. Clearing afterward would hide ament_index_python.
export PYTHONPATH=""
# ROS 2 setup scripts reference unset variables; disable nounset while sourcing.
set +u
# shellcheck disable=SC1091
source /opt/ros/jazzy/setup.bash
set -u
export PYTHONDONTWRITEBYTECODE=1

mkdir -p "${BUILD_DIR}"

echo "[1/3] Python syntax check..."
python3 -m compileall -q "${REPO_ROOT}/run_autonomous.py" "${SRC_DIR}"

echo "[2/3] Offline regression tests..."
(
    cd "${SRC_DIR}"
    python3 -m unittest discover -p 'test*.py' -v
)

echo "[3/3] Packaging simulation workspace..."
tar --exclude='__pycache__' \
    --exclude='*.pyc' \
    --exclude='test_logs' \
    --exclude='*_logs' \
    -czf "${ARCHIVE}" \
    -C "${REPO_ROOT}" \
    run_autonomous.py \
    README.md \
    Autonomous-Warehouse-Simulation

ls -lh "${ARCHIVE}"
echo "Done. Artifact ready: ${ARCHIVE}"
