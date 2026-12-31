# Swann / RaySharp camera lights & siren

This add-on connects to Swann NHD-865 and compatible RaySharp cameras on your network and
publishes their spotlight (floodlight) and siren to Home Assistant over MQTT. No NVR, Swann
Security app, or cloud account is needed.

Tested on the Swann NHD-865F. RaySharp builds cameras sold under several brands (Swann, Night
Owl, Lorex, Amcrest and others). Other models that use the same protocol are likely to work
but are untested; see the `ipc9988` project for the compatibility list.

## What you get

For each camera you list, Home Assistant creates two entities:

- `light.<name>_floodlight` - the spotlight: on/off and brightness
- `switch.<name>_siren` - the siren: on/off

`<name>` is the name you give the camera below. A camera named `front_door` becomes
`light.front_door_floodlight` and `switch.front_door_siren`.

## Options

- `mqtt_host`, `mqtt_port`, `mqtt_user`, `mqtt_pass`: your MQTT broker. With the official
  Mosquitto broker add-on, set `mqtt_host` to `core-mosquitto` and use the broker login you
  configured (or leave user/pass blank if it allows anonymous access).
- `cam_user`, `cam_pass`: the camera login. On Swann cameras this is usually `admin` with the
  password you set when you first configured the camera.
- `brightness`: floodlight brightness from 1 to 100, used when it is turned on.
- `cameras`: the cameras to control. Each entry has a `name` (used for the entity names) and
  the camera's `ip` address.

## Example configuration

    mqtt_host: core-mosquitto
    mqtt_port: 1883
    mqtt_user: ""
    mqtt_pass: ""
    cam_user: admin
    cam_pass: your-camera-password
    brightness: 80
    cameras:
      - name: front_door
        ip: 192.168.30.150
      - name: driveway
        ip: 192.168.30.151
      - name: backyard
        ip: 192.168.30.152

Give each camera a static IP or a DHCP reservation so its address does not change.

## Notes

- `host_network` is enabled so the add-on can reach both the cameras and the broker.
- The image installs the `ipc9988` library from a GitHub tarball
  (`ipc9988[mqtt] @ https://github.com/jglover/ipc9988/archive/refs/heads/main.tar.gz`), which
  needs no PyPI publish and no `git` binary. Switch to `ipc9988[mqtt]==1.0.0` once it is on PyPI,
  or point the URL at a tagged release archive to pin a version.
- Add-ons run only on Home Assistant OS and Supervised installs. On Container or Core installs,
  use the `ipc9988-ha-hass` HACS integration instead.
