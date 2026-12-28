# ASHA Desk Linux shell

GTK4 frontend for the existing BloodDesk engine. It keeps transport, cryptography and protocol in the engine.

## First milestone
- Oxide-red, limestone and charcoal interface.
- English UI; Persian RTL localization is a follow-up milestone.
- Start/stop `blooddesk host` and launch `blooddesk connect --id` lookup.

## Dependencies
Python 3, GTK 4, PyGObject, and a built BloodDesk engine on PATH or in `build/blooddesk`.

## Run
`python3 desktop/asha.py`

## Install
`sudo ./scripts/install-linux.sh`

Set `ASHA_ENGINE=/absolute/path/to/blooddesk` for a custom engine path.

## Known limitations
This is an initial shell, not a full remote-viewing client. Upstream Linux support currently has X11 capture/input only; Wayland portal capture/input and a Linux H.264 encoder are not implemented. The connect command currently performs rendezvous lookup and does not embed the browser viewer. This is not yet feature parity with Windows.
