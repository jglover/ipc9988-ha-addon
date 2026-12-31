FROM ghcr.io/home-assistant/base:latest

# Since Supervisor 2026.04.0 the BUILD_FROM arg is no longer provided by default,
# so the base image is pinned explicitly above.

RUN apk add --no-cache python3 py3-pip \
    && pip3 install --no-cache-dir --break-system-packages "ipc9988[mqtt] @ https://github.com/jglover/ipc9988/archive/refs/heads/main.tar.gz"

COPY run.sh agent.py /
RUN chmod a+x /run.sh

CMD [ "/run.sh" ]
