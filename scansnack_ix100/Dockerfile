ARG BUILD_FROM=ghcr.io/home-assistant/base-python:3.13-alpine3.23
FROM ${BUILD_FROM}

SHELL ["/bin/ash", "-o", "pipefail", "-c"]

# ScanSnack is installed from the pinned commit (iX100 validated, iX500/iX1500 experimental). git is only needed
# for that install; the package itself and its wheels are installed by pip.
RUN apk add --no-cache git \
    && pip install --no-cache-dir \
        "scansnap-bridge @ git+https://github.com/giannello/scansnack@f9d7dc1"

COPY rootfs /

RUN chmod a+x \
    /etc/s6-overlay/s6-rc.d/init-scansnack/run \
    /etc/s6-overlay/s6-rc.d/scansnack/run \
    /etc/s6-overlay/s6-rc.d/scansnack/finish

LABEL \
    io.hass.type="app" \
    org.opencontainers.image.source="https://github.com/giannello/scansnack-ha" \
    org.opencontainers.image.licenses="MIT"
