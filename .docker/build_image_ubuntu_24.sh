#!/usr/bin/env bash
# -----------------------------------------------------------------------------
# Build romrobotics/warehouse_vr_interaction_builder:ubuntu24 from .docker/Dockerfile
#
#   ./.docker/build_image_ubuntu_24.sh
#   IMAGE=myrepo/warehouse:u24 ./.docker/build_image_ubuntu_24.sh --no-cache
#
# The base image romrobotics/jazzy_desktop:base must exist locally. This script
# deliberately never runs `docker pull`.
# -----------------------------------------------------------------------------
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
BASE_IMAGE="${BASE_IMAGE:-romrobotics/jazzy_desktop:base}"
IMAGE="${IMAGE:-romrobotics/warehouse_vr_interaction_builder:ubuntu24}"
USER_UID="${USER_UID:-1000}"
USER_GID="${USER_GID:-1000}"

if ! docker image inspect "${BASE_IMAGE}" >/dev/null 2>&1; then
    echo "ERROR: base image '${BASE_IMAGE}' was not found locally." >&2
    echo "Load or import the base image first; this script does not run docker pull." >&2
    exit 1
fi

COMMON_ARGS=(
    --file "${SCRIPT_DIR}/Dockerfile"
    --pull=false
    --network host
    --build-arg "USER_UID=${USER_UID}"
    --build-arg "USER_GID=${USER_GID}"
    --tag "${IMAGE}"
    "$@"
    "${SCRIPT_DIR}"
)

echo "[1/2] Building ${IMAGE} from ${BASE_IMAGE}"
echo "      User ${USER_UID}:${USER_GID} (mr_robot)"

DOCKER_BUILDKIT=1 docker build "${COMMON_ARGS[@]}"

echo "[2/2] Verifying the new image..."
docker run --rm "${IMAGE}" bash -lc '
    set -e
    echo "--- user ---"
    test "$(id -u)" = "1000"
    test "$(id -un)" = "mr_robot"
    echo "mr_robot uid 1000: OK"
    echo "--- workspace ---"
    test -d /home/mr_robot/Desktop/Git/warehouse_vr_interaction
    echo "Desktop/Git workspace: OK"
    echo "--- ROS 2 + Gazebo ---"
    source /opt/ros/jazzy/setup.bash
    command -v ros2 >/dev/null
    command -v gz >/dev/null
    ros2 pkg prefix nav2_planner >/dev/null
    ros2 pkg prefix slam_toolbox >/dev/null
    ros2 pkg prefix ros_gz_bridge >/dev/null
    echo "ROS 2 Jazzy / Nav2 / SLAM Toolbox / ros_gz: OK"
    echo "--- Python ---"
    python3 -c "import PIL, yaml"
    echo "Pillow + PyYAML: OK"
'

echo "Done. Image ready: ${IMAGE}"
