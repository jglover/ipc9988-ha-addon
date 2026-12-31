#!/usr/bin/with-contenv bashio
# Options are read directly from /data/options.json by agent.py.
bashio::log.info "Starting ipc9988 MQTT agent"
exec python3 /agent.py
