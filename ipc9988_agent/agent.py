#!/usr/bin/env python3
"""ipc9988 Home Assistant add-on agent.

Reads add-on options from /data/options.json, then exposes each camera's floodlight and
siren to Home Assistant over MQTT discovery, bridging commands to the 9988 protocol via the
ipc9988 library. This is the add-on's own thin glue; the protocol lives in the library.
"""
from __future__ import annotations

import json
import os
import threading

import paho.mqtt.client as mqtt
from ipc9988 import Camera

OPTIONS = "/data/options.json"
DISCOVERY_PREFIX = "homeassistant"
NODE = "ipc9988"


def load_options() -> dict:
    with open(OPTIONS, encoding="utf-8") as fh:
        return json.load(fh)


def main() -> None:
    opt = load_options()
    cams = {c["name"]: c["ip"] for c in opt.get("cameras", [])}
    cam_user = opt.get("cam_user", "admin")
    cam_pass = opt.get("cam_pass", "")
    brightness = int(opt.get("brightness", 80))
    avail = "%s/status" % NODE

    def t(name, kind, leaf):
        return "%s/%s/%s/%s" % (NODE, name, kind, leaf)

    def device(name):
        return {"identifiers": ["%s_%s" % (NODE, name)], "name": "%s camera" % name,
                "manufacturer": "RaySharp OEM", "model": "NHD-865-class"}

    def discovery(client):
        for name in cams:
            light = {
                "name": "Floodlight", "unique_id": "%s_%s_floodlight" % (NODE, name),
                "object_id": "%s_floodlight" % name, "schema": "basic",
                "command_topic": t(name, "floodlight", "set"),
                "state_topic": t(name, "floodlight", "state"),
                "payload_on": "ON", "payload_off": "OFF",
                "brightness_command_topic": t(name, "floodlight", "bri/set"),
                "brightness_state_topic": t(name, "floodlight", "bri"),
                "brightness_scale": 100, "on_command_type": "first",
                "availability_topic": avail, "device": device(name),
            }
            siren = {
                "name": "Siren", "unique_id": "%s_%s_siren" % (NODE, name),
                "object_id": "%s_siren" % name,
                "command_topic": t(name, "siren", "set"),
                "state_topic": t(name, "siren", "state"),
                "payload_on": "ON", "payload_off": "OFF", "icon": "mdi:alarm-light",
                "availability_topic": avail, "device": device(name),
            }
            client.publish("%s/light/%s_%s_floodlight/config" % (DISCOVERY_PREFIX, NODE, name),
                           json.dumps(light), retain=True)
            client.publish("%s/switch/%s_%s_siren/config" % (DISCOVERY_PREFIX, NODE, name),
                           json.dumps(siren), retain=True)

    def act(client, name, kind, payload):
        cam = Camera(cams[name], cam_user, cam_pass)
        try:
            if kind == "light":
                cam.light_on(brightness) if payload == "ON" else cam.light_off()
                client.publish(t(name, "floodlight", "state"), payload, retain=True)
            elif kind == "bri":
                b = max(1, min(100, int(payload)))
                cam.light_on(b)
                client.publish(t(name, "floodlight", "bri"), str(b), retain=True)
                client.publish(t(name, "floodlight", "state"), "ON", retain=True)
            elif kind == "siren":
                cam.siren_on() if payload == "ON" else cam.siren_off()
                client.publish(t(name, "siren", "state"), payload, retain=True)
        except Exception as exc:  # noqa: BLE001
            print("%s %s failed: %s" % (name, kind, exc), flush=True)

    def on_connect(client, _u, _f, _rc, *_a):
        client.publish(avail, "online", retain=True)
        discovery(client)
        for name in cams:
            client.subscribe(t(name, "floodlight", "set"))
            client.subscribe(t(name, "floodlight", "bri/set"))
            client.subscribe(t(name, "siren", "set"))

    def on_message(client, _u, msg):
        p = msg.payload.decode(errors="replace").strip()
        for name in cams:
            if msg.topic == t(name, "floodlight", "set"):
                return _spawn(client, name, "light", p)
            if msg.topic == t(name, "floodlight", "bri/set"):
                return _spawn(client, name, "bri", p)
            if msg.topic == t(name, "siren", "set"):
                return _spawn(client, name, "siren", p)

    def _spawn(client, name, kind, payload):
        threading.Thread(target=act, args=(client, name, kind, payload), daemon=True).start()

    client = mqtt.Client()
    if opt.get("mqtt_user"):
        client.username_pw_set(opt["mqtt_user"], opt.get("mqtt_pass", ""))
    client.will_set(avail, "offline", retain=True)
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(opt.get("mqtt_host", "core-mosquitto"), int(opt.get("mqtt_port", 1883)), 60)
    client.loop_forever()


if __name__ == "__main__":
    main()
