# ipc9988-ha-addon

A Home Assistant add-on repository. It contains one add-on, "Swann / RaySharp camera lights &
siren", which exposes the spotlight and siren on Swann NHD-865 and compatible RaySharp cameras
to Home Assistant, with no NVR or Swann app. It builds on the
[`ipc9988`](https://github.com/jglover/ipc9988) library.

## Install

1. Settings > Add-ons > Add-on store > three-dot menu > Repositories.
2. Add `https://github.com/jglover/ipc9988-ha-addon`.
3. Install "Swann / RaySharp camera lights & siren", set your options, and start it.

Add-ons require Home Assistant OS or Supervised. For Container or Core installs, use the HACS
integration [`ipc9988-ha-hass`](https://github.com/jglover/ipc9988-ha-hass).

See `ipc9988_agent/DOCS.md` for configuration.
