# Swann / RaySharp camera lights & siren

Control the built-in spotlight (floodlight) and alarm siren on Swann NHD-865 and other
RaySharp-built IP cameras directly from Home Assistant, with no NVR and no Swann Security app
or cloud account.

Once configured, each camera shows up in Home Assistant as:

- a light you can turn on, turn off, and dim (the floodlight)
- a switch for the siren

Use them on dashboards, in automations (for example, turn the floodlight on when Frigate
detects a person), or on a schedule. Set the MQTT broker, the camera login, and your list of
cameras in the Configuration tab. See DOCS for details.
