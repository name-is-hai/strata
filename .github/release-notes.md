# Strata 1.1.48

- Fix startup registration of keyboards and media controls through the patched Aquamarine library
- Rebuild Hyprland utilities against compositor 0.56.2-3 to fix fresh-install dependency resolution
- Reject stale compositor dependency pins before release builds start
- After installing, log out and back in or reboot to load the patched compositor library
