# syntax=docker/dockerfile:1
# -----------------------------------------------------------------------------
# Runtime and build environment for warehouse_vr_interaction.
# Base image: romrobotics/jazzy_desktop:base (Ubuntu 24.04 + ROS 2 Jazzy).
#
#   ./.docker/build_image_ubuntu_24.sh
#
# The project source is mounted at runtime under
# /home/mr_robot/Desktop/Git/warehouse_vr_interaction; it is not copied here.
# -----------------------------------------------------------------------------
FROM romrobotics/jazzy_desktop:base

ARG DEBIAN_FRONTEND=noninteractive
ARG USER_UID=1000
ARG USER_GID=1000

# The base image may default to the mr_robot user; package installation must
# run as root. We switch back to mr_robot at the end of the image.
USER root

ENV DEBIAN_FRONTEND=noninteractive \
    LANG=C.UTF-8 \
    LC_ALL=C.UTF-8 \
    ROS_DISTRO=jazzy \
    HOME=/home/mr_robot

SHELL ["/bin/bash", "-o", "pipefail", "-c"]

# ---- 1. Base utilities, Python imaging, and headless/software GUI libs -----
RUN mkdir -p /var/lib/apt/lists/partial \
    && apt-get -o Acquire::Retries=5 update \
    && apt-get -o Acquire::Retries=5 install -y --no-install-recommends \
        ca-certificates curl wget git gnupg lsb-release sudo file tar \
        python3-pil python3-yaml iproute2 procps \
        libopenxr-dev libyaml-cpp-dev \
        qtbase5-dev qtdeclarative5-dev qtquickcontrols2-5-dev \
        libx11-dev libxrandr-dev libgl1-mesa-dev libegl1-mesa-dev \
        libgl1 libegl1 libgl1-mesa-dri libxkbcommon-x11-0 \
    && rm -rf /var/lib/apt/lists/*

# ---- 2. ROS 2 Jazzy packages used by the warehouse stack --------------------
# Use the ROS apt source already present in the base image; add it only when
# a derived base image does not provide it.
RUN set -eux; \
    if ! compgen -G "/etc/apt/sources.list.d/ros2*.list" >/dev/null \
       && ! compgen -G "/etc/apt/sources.list.d/ros2*.sources" >/dev/null; then \
        curl -fsSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key \
            -o /usr/share/keyrings/ros-archive-keyring.gpg; \
        echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo "${UBUNTU_CODENAME}") main" \
            > /etc/apt/sources.list.d/ros2.list; \
    fi; \
    apt-get -o Acquire::Retries=5 update; \
    apt-get -o Acquire::Retries=5 install -y --no-install-recommends \
        ros-jazzy-ros-gz \
        ros-jazzy-navigation2 \
        ros-jazzy-nav2-bringup \
        ros-jazzy-slam-toolbox \
        ros-jazzy-rmw-fastrtps-cpp; \
    rm -rf /var/lib/apt/lists/*

# ---- 2b. Keep base-image ROS libraries ABI-matched to newer nav2 packages ----
# The base image can carry an older diagnostic_updater than the nav2 packages
# installed above. nav2_lifecycle_manager then fails with an undefined
# diagnostic_updater::Updater constructor symbol before Nav2 can activate.
RUN apt-get -o Acquire::Retries=5 update \
    && apt-get -o Acquire::Retries=5 install -y --no-install-recommends \
        --only-upgrade ros-jazzy-diagnostic-updater \
    && rm -rf /var/lib/apt/lists/*

# ---- 3. Shell profile: source ROS 2 Jazzy for login shells ------------------
RUN printf '%s\n' 'source /opt/ros/jazzy/setup.bash' \
        > /etc/profile.d/ros-jazzy.sh \
    && chmod 0644 /etc/profile.d/ros-jazzy.sh

# ---- 4. User mr_robot with uid/gid 1000 and Desktop/Git workspace -----------
RUN set -eux; \
    if getent passwd "${USER_UID}" >/dev/null 2>&1; then \
        existing="$(getent passwd "${USER_UID}" | cut -d: -f1)"; \
        if [ -n "${existing}" ] && [ "${existing}" != "mr_robot" ]; then \
            userdel -r "${existing}" 2>/dev/null || true; \
        fi; \
    fi; \
    if ! id -u mr_robot >/dev/null 2>&1; then \
        groupadd --gid "${USER_GID}" mr_robot 2>/dev/null || true; \
        useradd --create-home --uid "${USER_UID}" --gid "${USER_GID}" \
            --shell /bin/bash mr_robot; \
    fi; \
    install -d -o "${USER_UID}" -g "${USER_GID}" -m 0755 \
        /home/mr_robot/Desktop/Git/warehouse_vr_interaction; \
    printf '%s\n' 'mr_robot ALL=(ALL) NOPASSWD:ALL' \
        > /etc/sudoers.d/mr_robot; \
    chmod 0440 /etc/sudoers.d/mr_robot; \
    chown -R "${USER_UID}:${USER_GID}" /home/mr_robot; \
    git config --system --add safe.directory \
        /home/mr_robot/Desktop/Git/warehouse_vr_interaction

USER mr_robot
WORKDIR /home/mr_robot/Desktop/Git/warehouse_vr_interaction
CMD ["bash"]
