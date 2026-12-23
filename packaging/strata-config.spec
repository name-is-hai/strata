Name:           strata-config
# Preserve upgrades from the 4.0.0-alpha development packages.
Epoch:          1
Version:        1.1.23
Release:        28%{?dist}
Summary:        Desktop configuration defaults for Strata

License:        MIT AND LicenseRef-Win11OSX AND GPL-2.0-or-later AND LGPL-3.0-or-later AND CC-BY-SA-4.0 AND CC-BY-SA-3.0 AND CC-BY-3.0 AND CC0-1.0
URL:            https://github.com/name-is-hai/strata
Source0:        %{name}-%{version}.tar.gz
Source1:        https://github.com/alchemy/waycast/releases/download/v0.6.1/waycast-v0.6.1-linux-amd64.tar.gz
Source2:        https://github.com/alchemy/doubletake/releases/download/v0.4.0-alchemy.5/doubletake-v0.4.0-alchemy.5-linux-amd64.tar.gz
Source3:        https://github.com/MuNeNiCK/hypr-rdp/releases/download/v0.1.7/hypr-rdp-v0.1.7-x86_64-linux.tar.gz
%global aether_version 5.1.0
Source4:        https://github.com/omacom/aether/releases/download/v%{aether_version}/aether-linux-amd64
Source5:        https://github.com/omacom/aether/archive/refs/tags/v%{aether_version}.tar.gz

ExclusiveArch:   x86_64
BuildRequires:    cmake
BuildRequires:    gcc-c++
BuildRequires:    ninja-build
BuildRequires:    pkgconf-pkg-config
BuildRequires:    qt6-qtbase-devel >= 6.8
BuildRequires:    layer-shell-qt-devel
BuildRequires:    wayland-devel
BuildRequires:    wayland-protocols-devel
BuildRequires:    libdeflate-devel
BuildRequires:    libevdev-devel
BuildRequires:    python3
BuildRequires:    jq
BuildRequires:    socat
BuildRequires:    cargo >= 1.98
BuildRequires:    rust >= 1.98
BuildRequires:    systemd-rpm-macros
BuildRequires:    firewalld-filesystem
BuildRequires:    dbus-daemon

Requires(post): sed
Requires:       authselect
Requires:       hyprland-desktop-core
Requires:       hyprland-desktop-services
Requires:       ghostty
Requires:       nautilus
# Image thumbnail generation for Nautilus on Fedora.
Requires:       glycin-thumbnailer
Requires:       neovim
Requires:       quickshell >= 0.3.1
Requires:       layer-shell-qt
Requires:       cliphist >= 0.7.0
Requires:       hypridle
Requires:       hyprsunset
Requires:       hyprpicker
Requires:       hyprcursor >= 0.1.11
# Private Hyprland SONAME provides cannot serve the public theme utility.
Requires:       hyprlang
Requires:       libevdev
Requires:       python3
Requires:       webkit2gtk4.1
Requires:       dnf5
Requires:       rpm
Requires:       sudo
Requires:       wf-recorder
Requires:       pipewire-utils
Requires:       pulseaudio-utils
Requires:       pam
Requires:       gnome-keyring
Requires:       gnome-keyring-pam
Requires:       strata-lock-auth >= 0.1-4
Requires:       fcitx5
Requires:       fcitx5-gtk
# Fedora's Qt input plugin pins the exact Qt build. Keep it when compatible,
# while allowing native Wayland input during Fedora's Qt update transitions.
Recommends:     fcitx5-qt
# The settings GUI also links against the version-locked Qt plugin.
Recommends:     fcitx5-configtool
Requires:       fcitx5-unikey
Requires:       ImageMagick
Requires:       gawk
Requires:       libxkbcommon-utils
Requires:       luajit
Requires:       ffmpegthumbnailer
Requires:       gum
Requires:       nm-connection-editor
Requires:       dnsmasq
Requires:       iw
Requires:       NetworkManager-wifi
Requires:       nftables
Requires:       curl
# Same-session RDP server and client, ready without manual package installs.
Requires:       openssl
Requires:       firewalld
Requires:       remmina
Requires:       remmina-plugins-rdp
Requires:       libva
Requires:       libva-utils
Requires:       mesa-libgbm
Requires:       pipewire-libs
Requires:       libxkbcommon
Requires:       dracut
Requires:       plymouth
Requires:       plymouth-system-theme
Requires:       plymouth-plugin-two-step
Requires:       kmod
Requires:       file
Requires:       desktop-file-utils
Requires:       git-core
Requires:       tar
Requires:       jq
Requires:       socat
Requires:       xrandr
Requires:       perl(Encode)
Requires:       perl(Fcntl)
Requires:       perl(IO::Handle)
Requires:       imv
Requires:       ffmpeg-free
Requires:       celluloid >= 1:0.30-3
Requires:       strata-casting = 1:%{version}-%{release}
Requires:       zenity
Requires:       util-linux-core
Requires:       qt6-qtimageformats
Requires:       qt6-qtsvg
Requires:       tesseract
Requires:       tesseract-langpack-eng
Requires:       upower
Requires:       findutils
Requires:       coreutils
Requires:       glib2
Requires:       gjs
Requires:       at-spi2-core
Requires:       polkit
Requires:       qrencode
Requires:       jetbrains-mono-nerd-fonts
Requires:       google-noto-sans-cjk-fonts
Requires:       google-noto-emoji-color-fonts
Requires:       yaru-icon-theme

%description
Versioned Hyprland, Quickshell, UWSM and portal defaults for Strata.
RPM-owned defaults remain under /usr/share while a small set of
Strata-specific user entry files is installed only when explicitly requested.
Personal application configuration belongs in the separate dotfiles repository.

%package -n strata-casting
Summary:        Wireless display and media casting backends for Strata
License:        MIT AND LGPL-3.0-only
Requires:       strata-waycast = 1:%{version}-%{release}
Requires:       strata-doubletake = 1:%{version}-%{release}
Requires:       strata-cast = 1:%{version}-%{release}

%description -n strata-casting
Backends for Strata's wireless display and media-casting panels.

%package -n strata-waycast
Summary:        Miracast with Fedora firewalld networking
License:        MIT
Requires:       firewalld
Requires:       NetworkManager-wifi
Requires:       wpa_supplicant
Requires:       dnsmasq
Requires:       iw
Requires:       iproute
Requires:       polkit
Requires:       gstreamer1-plugins-base
Requires:       gstreamer1-plugins-good
Requires:       gstreamer1-plugins-bad-free
Requires:       gstreamer1-plugin-openh264
Requires:       gstreamer1-plugins-ugly
Requires:       gstreamer1
Requires:       pipewire-gstreamer
Requires:       xdg-desktop-portal-hyprland
Requires:       perl(IO::Socket::UNIX)

%description -n strata-waycast
Waycast Miracast sender with Strata's session-scoped firewalld adapter.
The upstream release sender is checksum verified; its privileged networking
helper is built from the vendored source with the Fedora adaptation.

%package -n strata-doubletake
Summary:        AirPlay screen mirroring and extended desktops
License:        LGPL-3.0-only
Requires:       gstreamer1-plugins-base
Requires:       gstreamer1-plugins-good
Requires:       gstreamer1-plugins-bad-free
Requires:       gstreamer1-plugin-openh264
Requires:       gstreamer1
Requires:       pipewire-gstreamer
Requires:       pulseaudio-utils
Requires:       xdg-desktop-portal-hyprland

%description -n strata-doubletake
Pinned alchemy Doubletake AirPlay sender with per-receiver Mirror and
Extend modes. Receivers and encoder capabilities determine availability.

%package -n strata-cast
Summary:        Cast local media to DLNA, Google Cast and AirPlay receivers
License:        MIT
Requires:       strata-waycast = 1:%{version}-%{release}
Requires:       ffmpeg-free
Requires:       libavcodec-freeworld
Requires:       firewalld
Requires:       polkit
Requires:       iproute
Requires:       systemd

%description -n strata-cast
Strata's adaptation of UniCast, built from pinned source. The user daemon
starts on demand and uses runtime firewalld rules for the selected receiver.

%prep
%autosetup
printf 'af118d64e7f2d3cbab30806fd274b3d128e6c796e176a59b1d3e5a75a83e3a21  %%s\n' '%{SOURCE1}' | sha256sum -c -
printf 'ff60045c443c49e5b98810a42e7f35b2495fab54036eb16d187716899b66a1b2  %%s\n' '%{SOURCE2}' | sha256sum -c -
tar -xzf %{SOURCE1}
tar -xzf %{SOURCE2}
printf 'bf8b42a1764e420001cd4b3f672d94165e4203f21ff38de269ec67aa75eeba58  %%s\n' '%{SOURCE3}' | sha256sum -c -
mkdir hypr-rdp-upstream
tar -xzf %{SOURCE3} -C hypr-rdp-upstream --no-same-owner -- hypr-rdp LICENSE
printf '5d6177da0c80ee8705721edd5234cced60b4ab5a1cdf6365a679887c16b09be5  %%s\n' '%{SOURCE4}' | sha256sum -c -
printf '56c39f07d02e37a6193ad62f2113723406e3da108173676543cc7d33c46d1740  %%s\n' '%{SOURCE5}' | sha256sum -c -
tar -xzf %{SOURCE5} --no-same-owner -- aether-%{aether_version}/LICENSE aether-%{aether_version}/icon.png
cp aether-%{aether_version}/LICENSE AETHER-LICENSE

%build
g++ %{optflags} -std=c++17 native/strata-font-ink.cpp $(pkg-config --cflags --libs Qt6Gui) -o strata-font-ink
gcc %{optflags} -std=c11 third_party/wiggle/scripts/wiggle-monitor.c \
    $(pkg-config --cflags --libs libevdev) -lm -o strata-wiggle-monitor
cmake -S third_party/strata-snip -B strata-snip-build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DBUILD_TESTING=OFF \
    -DCMAKE_INSTALL_PREFIX=%{_prefix} \
    -DCMAKE_INSTALL_BINDIR=share/strata/bin
cmake --build strata-snip-build --parallel

# Cargo.lock files pin all crate versions. Build in the network-enabled Strata
# container; runtime machines require neither a compiler nor a Rust toolchain.
CARGO_TARGET_DIR="${STRATA_CASTING_BUILD_CACHE:-$PWD/casting-target}" cargo build --release --locked --manifest-path third_party/waycast/Cargo.toml -p waycast-networkd
CARGO_TARGET_DIR="${STRATA_CASTING_BUILD_CACHE:-$PWD/casting-target}" cargo build --release --locked --manifest-path third_party/strata-cast/Cargo.toml

%check
CARGO_TARGET_DIR="${STRATA_CASTING_BUILD_CACHE:-$PWD/casting-target}" cargo test --locked --manifest-path third_party/waycast/Cargo.toml -p waycast-networkd --lib
CARGO_TARGET_DIR="${STRATA_CASTING_BUILD_CACHE:-$PWD/casting-target}" cargo test --locked --manifest-path third_party/strata-cast/Cargo.toml

%install
install -Dpm755 hypr-rdp-upstream/hypr-rdp %{buildroot}%{_datadir}/strata/rdp/hypr-rdp
install -Dpm0755 %{SOURCE4} %{buildroot}%{_datadir}/strata/aether/aether
install -Dpm0644 aether-%{aether_version}/icon.png %{buildroot}%{_datadir}/strata/aether/icon.png
install -Dpm0644 defaults/applications/aether.desktop %{buildroot}%{_datadir}/applications/aether.desktop
install -Dpm0644 defaults/applications/li.oever.aether.url-handler.desktop \
    %{buildroot}%{_datadir}/applications/li.oever.aether.url-handler.desktop
DESTDIR=%{buildroot} cmake --install strata-snip-build
install -Dpm 0755 strata-font-ink %{buildroot}%{_datadir}/strata/bin/strata-font-ink
install -Dpm 0755 strata-wiggle-monitor %{buildroot}%{_datadir}/strata/bin/strata-wiggle-monitor
install -Dpm 0755 third_party/wiggle/scripts/wiggle-discover-cursor %{buildroot}%{_datadir}/strata/bin/strata-wiggle-discover-cursor
# Keep the upstream entrypoint while giving the Strata dispatcher its metadata.
sed -i '2i# strata:summary=Inspect cursor theme capabilities\n# strata:hidden=true' %{buildroot}%{_datadir}/strata/bin/strata-wiggle-discover-cursor
install -Dpm 0644 defaults/udev/70-strata-wiggle.rules %{buildroot}%{_prefix}/lib/udev/rules.d/70-strata-wiggle.rules
install -Dpm 0644 defaults/dracut/60-strata-early-graphics.conf %{buildroot}%{_prefix}/lib/dracut/dracut.conf.d/60-strata-early-graphics.conf

install -d %{buildroot}%{_datadir}/strata/user-config
cp -a config/hypr config/uwsm config/xdg-desktop-portal config/gtk-3.0 config/gtk-4.0 config/imv \
    %{buildroot}%{_datadir}/strata/user-config/
install -Dpm 0644 defaults/strata/shell.toml \
    %{buildroot}%{_datadir}/strata/user-config/strata/shell.toml

install -d %{buildroot}%{_datadir}/icons
cp -a defaults/icons/Win11OSX %{buildroot}%{_datadir}/icons/

install -d %{buildroot}%{_datadir}/strata/default
cp -a defaults/. %{buildroot}%{_datadir}/strata/default/

install -d %{buildroot}%{_datadir}/strata/config/strata
cp -a defaults/strata/shell.json defaults/strata/shell.toml defaults/strata/extensions defaults/strata/hooks \
    %{buildroot}%{_datadir}/strata/config/strata/

install -Dpm 0644 systemd/strata-stay-awake.service \
    %{buildroot}%{_prefix}/lib/systemd/user/strata-stay-awake.service
install -d %{buildroot}%{_datadir}/strata/greeter
install -Dpm 0644 defaults/greeter/shell.qml \
    %{buildroot}%{_datadir}/strata/greeter/shell.qml
install -Dpm 0644 defaults/greeter/hyprland.lua \
    %{buildroot}%{_datadir}/strata/greeter/hyprland.lua
install -Dpm 0644 defaults/greeter/config.toml \
    %{buildroot}%{_datadir}/strata/greeter/config.toml
install -Dpm 0644 defaults/greeter/theme.conf \
    %{buildroot}%{_datadir}/strata/greeter/theme.conf
ln -s ../shell/Commons %{buildroot}%{_datadir}/strata/greeter/Commons
ln -s ../shell/Ui %{buildroot}%{_datadir}/strata/greeter/Ui
default_theme=$(jq -er '.theme' defaults/theme.json)
default_background=$(jq -er '.background' defaults/theme.json)
install -Dpm 0644 "themes/$default_theme/backgrounds/$default_background" \
    %{buildroot}%{_datadir}/strata/greeter/background.jpg
install -Dpm 0644 defaults/fontconfig/66-strata-jetbrains-mono-nerd.conf \
    %{buildroot}%{_sysconfdir}/fonts/conf.d/66-strata-jetbrains-mono-nerd.conf
install -Dpm 0644 defaults/mpv/mpv.conf \
    %{buildroot}%{_sysconfdir}/mpv/mpv.conf
install -Dpm 0644 defaults/glib-2.0/90-strata-celluloid.gschema.override \
    %{buildroot}%{_datadir}/glib-2.0/schemas/90-strata-celluloid.gschema.override
install -Dpm 0644 defaults/polkit-1/rules.d/49-strata-greeter.rules \
    %{buildroot}%{_sysconfdir}/polkit-1/rules.d/49-strata-greeter.rules

cp -a shell themes docs %{buildroot}%{_datadir}/strata/
find %{buildroot}%{_datadir}/strata -type f -name '*.pyc' -delete
find %{buildroot}%{_datadir}/strata -depth -type d -name '__pycache__' -empty -delete
install -Dpm 0644 defaults/applications/strata-editor.desktop \
    %{buildroot}%{_datadir}/applications/strata-editor.desktop
install -Dpm 0644 defaults/applications/strata-image-editor.desktop \
    %{buildroot}%{_datadir}/applications/strata-image-editor.desktop
install -Dpm 0644 defaults/applications/hyprland-mimeapps.list \
    %{buildroot}%{_datadir}/applications/hyprland-mimeapps.list
cp -a runtime-version %{buildroot}%{_datadir}/strata/version

install -d %{buildroot}%{_datadir}/quickshell/strata
cp -al %{buildroot}%{_datadir}/strata/shell/. \
    %{buildroot}%{_datadir}/quickshell/strata/

# One canonical command directory, including the strata dispatcher.
# UWSM exports it in PATH; system consumers use explicit paths below.
for script in bin/*; do
    install -Dpm 0755 "$script" %{buildroot}%{_datadir}/strata/bin/"$(basename "$script")"
done

install -Dpm755 waycast-v0.6.1-linux-amd64/waycast %{buildroot}%{_datadir}/strata/bin/waycast
install -Dpm755 "${STRATA_CASTING_BUILD_CACHE:-$PWD/casting-target}/release/waycast-networkd" %{buildroot}%{_datadir}/strata/bin/strata-waycast-networkd
install -Dpm755 doubletake-v0.4.0-alchemy.5-linux-amd64/doubletake %{buildroot}%{_datadir}/strata/bin/doubletake
install -Dpm755 doubletake-v0.4.0-alchemy.5-linux-amd64/doubletake-ctl %{buildroot}%{_datadir}/strata/bin/doubletake-ctl
install -Dpm755 "${STRATA_CASTING_BUILD_CACHE:-$PWD/casting-target}/release/strata-castd" %{buildroot}%{_datadir}/strata/bin/strata-castd
install -Dpm644 packaging/casting/strata-castd.service %{buildroot}%{_userunitdir}/strata-castd.service
install -Dpm644 packaging/casting/strata-waycast-networkd.service %{buildroot}%{_unitdir}/strata-waycast-networkd.service
install -Dpm644 packaging/casting/org.waycast.Network1.service %{buildroot}%{_datadir}/dbus-1/system-services/org.waycast.Network1.service
install -Dpm644 packaging/casting/org.waycast.Network1.conf %{buildroot}%{_datadir}/dbus-1/system.d/org.waycast.Network1.conf
install -Dpm644 packaging/casting/org.waycast.network.policy %{buildroot}%{_datadir}/polkit-1/actions/org.waycast.network.policy
install -Dpm644 packaging/casting/60-waycast-network.rules %{buildroot}%{_datadir}/polkit-1/rules.d/60-waycast-network.rules
install -Dpm644 packaging/casting/strata-wireless.xml %{buildroot}%{_prefix}/lib/firewalld/zones/strata-wireless.xml

%post
# greetd owns its /etc config. Migrate only our former packaged command,
# preserving unrelated login managers and custom greetd session commands.
if [ -f /etc/greetd/config.toml ]; then
    sed -i 's|^command = "/usr/bin/strata-greeter-session"$|command = "/usr/share/strata/bin/strata-greeter-session"|' /etc/greetd/config.toml
fi

# Select Strata's login-only PAM service for existing managed greeter configs.
# The helper preserves explicit custom policies and never restarts greetd.
if [ -x /usr/share/strata/bin/strata-greeter-auth-configure ]; then
    /usr/share/strata/bin/strata-greeter-auth-configure || echo "Strata: greeter authentication setup needs review." >&2
fi

%posttrans
# Run after fprintd/PAM dependencies have been installed, including fresh installs.
if [ -x /usr/share/strata/bin/strata-fingerprint-configure ]; then
    /usr/share/strata/bin/strata-fingerprint-configure || echo "Strata: fingerprint authentication setup needs review." >&2
fi

# Kernel installation can finish before an optional akmod has been built.
# Refresh opted-in boot images after the actual module RPM is installed too.
%transfiletriggerin -- /lib/modules /usr/lib/modules
if [ -x /usr/share/strata/bin/strata-boot-displays ] && [ -f /etc/strata/early-graphics ]; then
    sed -nE 's@^/(usr/)?lib/modules/([^/]+)/.*@\2@p' | sort -u | while IFS= read -r kernel; do
        /usr/share/strata/bin/strata-boot-displays --sync "$kernel" || echo "Strata: boot display refresh failed for $kernel; previous image retained." >&2
    done
fi

%post -n strata-waycast
%systemd_post strata-waycast-networkd.service
%firewalld_reload

%preun -n strata-waycast
%systemd_preun strata-waycast-networkd.service

%postun -n strata-waycast
%systemd_postun_with_restart strata-waycast-networkd.service
%firewalld_reload

%post -n strata-cast
%systemd_user_post strata-castd.service

%preun -n strata-cast
%systemd_user_preun strata-castd.service

%postun -n strata-cast
%systemd_user_postun strata-castd.service

%files
%license hypr-rdp-upstream/LICENSE
%license AETHER-LICENSE
%{_prefix}/lib/dracut/dracut.conf.d/60-strata-early-graphics.conf
%license defaults/icons/Win11OSX/LICENSE.txt
%license LICENSE third_party/wiggle/LICENSE shell/plugins/services/media/MEDIA-CONTROL-LICENSE shell/plugins/panels/wireless-display/LICENSE shell/plugins/panels/cast/LICENSE
%license shell/plugins/services/keyboard-osd/KEYGLOW-LICENSE shell/plugins/services/keyboard-osd/LOCK-KEYS-LICENSE
%license shell/plugins/services/shortcut-guide/LICENSE
%license shell/plugins/services/shortcut-guide/KEY-PROMOTER-LICENSE
%license shell/plugins/notifications/center/LICENSE shell/plugins/notifications/center/LICENSE-LUCIDE shell/plugins/notifications/center/LICENSE-OMARCHY
%license shell/plugins/theme-picker/LICENSE
%license shell/plugins/panels/power/POWER-INSIDE-LICENSE
%license shell/plugins/services/system-sounds/sounds/strata/LICENSES/
%doc docs/strata-config.md
%{_prefix}/lib/udev/rules.d/70-strata-wiggle.rules
%{_datadir}/applications/strata-snip.desktop
%{_datadir}/applications/aether.desktop
%{_datadir}/applications/li.oever.aether.url-handler.desktop
%{_datadir}/strata/aether/
%{_datadir}/applications/strata-editor.desktop
%{_datadir}/applications/strata-image-editor.desktop
%{_datadir}/applications/hyprland-mimeapps.list
%license %{_datadir}/licenses/strata-snip/
%{_prefix}/lib/systemd/user/strata-stay-awake.service
%config(noreplace) %{_sysconfdir}/fonts/conf.d/66-strata-jetbrains-mono-nerd.conf
%config(noreplace) %{_sysconfdir}/mpv/mpv.conf
%{_datadir}/glib-2.0/schemas/90-strata-celluloid.gschema.override
%config(noreplace) %{_sysconfdir}/polkit-1/rules.d/49-strata-greeter.rules
%{_datadir}/icons/Win11OSX/
%dir %{_datadir}/strata
%{_datadir}/strata/bin/
%exclude %{_datadir}/strata/bin/strata-castd
%exclude %{_datadir}/strata/bin/strata-waycast-networkd
%exclude %{_datadir}/strata/bin/waycast
%exclude %{_datadir}/strata/bin/doubletake
%exclude %{_datadir}/strata/bin/doubletake-ctl
%{_datadir}/strata/config/
%{_datadir}/strata/default/
%{_datadir}/strata/docs/
%{_datadir}/strata/rdp/
%{_datadir}/strata/shell/
%{_datadir}/strata/themes/
%{_datadir}/strata/user-config/
%{_datadir}/strata/version
%dir %{_datadir}/strata/greeter
%{_datadir}/strata/greeter/Commons
%{_datadir}/strata/greeter/Ui
%{_datadir}/strata/greeter/config.toml
%{_datadir}/strata/greeter/hyprland.lua
%{_datadir}/strata/greeter/shell.qml
%{_datadir}/strata/greeter/theme.conf
%config(noreplace) %{_datadir}/strata/greeter/background.jpg
%{_datadir}/quickshell/strata/

%files -n strata-casting
%license LICENSE

%files -n strata-waycast
%license third_party/waycast/LICENSE
%{_datadir}/strata/bin/waycast
%{_datadir}/strata/bin/strata-waycast-networkd
%{_unitdir}/strata-waycast-networkd.service
%{_datadir}/dbus-1/system-services/org.waycast.Network1.service
%{_datadir}/dbus-1/system.d/org.waycast.Network1.conf
%{_datadir}/polkit-1/actions/org.waycast.network.policy
%{_datadir}/polkit-1/rules.d/60-waycast-network.rules
%{_prefix}/lib/firewalld/zones/strata-wireless.xml

%files -n strata-doubletake
%license doubletake-v0.4.0-alchemy.5-linux-amd64/LICENSE doubletake-v0.4.0-alchemy.5-linux-amd64/COPYING.GPL
%{_datadir}/strata/bin/doubletake
%{_datadir}/strata/bin/doubletake-ctl

%files -n strata-cast
%license third_party/strata-cast/LICENSE
%{_datadir}/strata/bin/strata-castd
%{_userunitdir}/strata-castd.service

%changelog
* Wed Dec 23 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-28
- Use adaptive foreground colors for third-party bar widgets at their own slot positions.

* Wed Dec 23 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-27
- Keep the Fcitx Qt plugin recommended so Fedora Qt updates do not block installation.

* Wed Dec 23 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-26
- Bundle Aether 5.1 with the Strata theme bridge and update the default Hyprland blur.

* Thu Dec 10 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-25
- Reduce clipboard search and scrolling work by updating rows in place, reusing delegates, and bounding rendered previews.

* Wed Dec 09 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-24
- Add repeating Super+Ctrl+arrow shortcuts to resize the focused window in 20-pixel steps.

* Sun Nov 29 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-23
- Keep greeter startup working when diagnostic logs cannot be opened or written
- Cap greeter logs at 1 MiB and preserve text login when temporary storage fails

* Thu Nov 26 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-22
- Cache transparent-bar wallpaper samples and skip unchanged sampling requests
- Bound image processing resources and serialize decoders across shell restarts

* Sun Nov 22 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-21
- Reject mismatched compositor dependency pins before starting release builds

* Sat Nov 21 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-20
- Refresh Shortcut Guide catalogs without reloading Hyprland or cycling closed laptop displays
- Preserve input observers during catalog refresh and apply guide enable/disable directly

* Fri Nov 20 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-19
- Skip shell configuration notifications when the effective settings have not changed

* Fri Nov 20 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-18
- Avoid overlapping RDP and physical outputs during connection and layout restoration

* Fri Nov 20 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-17
- Prefer the Nautilus file chooser through the GNOME portal with GTK fallback

* Tue Nov 17 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-16
- Use only the RDP virtual display at the desktop origin and restore physical outputs on disconnect
- Start greeter fingerprint authentication when enrollment queries are permission restricted

* Fri Nov 13 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-15
- Serialize RDP disconnect restoration and exclude capture outputs from physical external display detection

* Fri Nov 13 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-14
- Add a persistent Display Layout switch for disabling the laptop display when the lid closes

* Fri Nov 13 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-13
- Remove the RDP virtual monitor after disconnect and recreate it on the next connection

* Fri Nov 13 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-12
- Make bar transparency toggle immediately without waiting for wallpaper contrast sampling

* Fri Nov 13 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-11
- Automatically prepare Intel and AMD video codecs and verify RDP hardware encoding with software fallback

* Fri Nov 13 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-10
- Accept direct authenticated RDP on all IPv4 and IPv6 interfaces without SSH tunneling
- Configure the RDP firewall service on active and default zones through pkexec

* Fri Nov 13 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-9
- Bundle the verified RDP server and install Remmina with its RDP runtime dependencies
- Add SSH-alias RDP connections with keyboard capture enabled and automatic first-use server setup
- Accept exact and indexed virtual display names and recover interrupted RDP startup

* Mon Nov 09 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-8
- Add date, abbreviated month, ISO week and time with seconds to the clock format cycle

* Mon Nov 09 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-7
- Temporarily deactivate the laptop output on lid close and restore its saved layout on opening
- Monitor lid changes with system-default power handling and support logind lid detection on fresh installs

* Mon Nov 09 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-6
- Add Use password to Polkit fingerprint prompts with immediate fallback in the same authorization request

* Sat Nov 07 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-5
- Prepare signed NVIDIA modules and guide one-time MOK enrollment with Secure Boot enabled
- Verify enrollment using certificate fingerprints instead of unreliable mokutil exit status

* Sat Nov 07 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-4
- Include independently released Celluloid RPMs in repository assembly and verify their pinned version

* Sat Nov 07 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-3
- Preserve monitor rotation, position and resolution during laptop wake scale corrections

* Sat Nov 07 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-2
- Import independently released Celluloid RPMs instead of compiling the player in Strata

* Sat Nov 07 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.23-1
- Use the preview-enabled Celluloid fork with video defaults and separate windows
- Show friendly application names in audio controls

* Thu Nov 05 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.22-1
- Keep the battery fill green when fully charged on AC power; show the bolt only during active charging

* Thu Nov 05 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.21-1
- Draw the battery percentage inside a theme-aware capsule on horizontal bars
- Show charging and low-battery states while preserving the compact glyph toggle

* Thu Nov 05 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.20-1
- Hide fingerprint errors on machines without a reader or enrolled prints
- Show Polkit fingerprint scan instructions and mismatch errors with password fallback

* Sat Oct 31 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.19-1
- Enable Fedora fingerprint authentication for supported readers with password fallback
- Add managed AppImage launchers, icons and dynamic desktop font integration for ZaDark
- Install the image thumbnailer required by Nautilus

* Sat Oct 31 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.18-1
- Show fingerprint placement, mismatch and retry messages on the session lock screen
- Keep fingerprint status separate from password failures and suppress stale feedback after unlock

* Sat Oct 31 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.17-1
- Preserve disabled display position, scale, mode and rotation across reboot
- Keep browser launches on the workspace where the shortcut was pressed

* Sat Oct 31 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.16-1
- Start greeter fingerprint scanning automatically and retry failed scans
- Keep password entry available during fingerprint scans and preserve queued submissions

* Sat Oct 31 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.15-1
- Add fingerprint login to the greeter with a bounded scan window and password fallback
- Migrate managed greeter PAM settings while preserving custom policies and auto-login configurations

* Fri Oct 30 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.14-1
- Install Intel Arrow Lake audio and Wi-Fi firmware conditionally during desktop setup
- Fix full-width dropdown hover highlights and pointer selection
- Add optional experimental same-session RDP setup with workspace recovery and physical-screen blanking

* Sun Oct 25 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.13-1
- Refresh cached lock state after Quickshell unlock notifications so the shortcut guide resumes after unlocking

* Sun Oct 25 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.12-1
- Fix shared panel clipping using the actual window rendering scale and remove the obsolete plugin patch

* Sun Oct 25 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.11-1
- Dock headers only from visible plugin pages, select the first hero consistently, and include the optional Isobar card-border patch

* Sat Oct 24 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.10-1
- Start empty bootstrap workspaces at local desktop 1 on every monitor while preserving occupied and restored desktops

* Sat Oct 24 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.9-1
- Add the Strata default sound theme with all 19 event cues, balanced imported sounds, attribution and licenses

* Fri Oct 23 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.8-1
- Prepare hardware-aware early graphics and graphical Plymouth support for Fedora boot displays

* Fri Oct 23 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.7-1
- Add per-device USB mouse configuration access with removable udev approvals
- Redesign Mouse and Display Layout with responsive columns and fixed header actions
- Show installed and available versions in update tooltips and review

* Fri Oct 23 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.6-1
- Keep the enlarged mouse cursor above overlay panels
- Remove spacing overrides and scale spacing automatically with text size

* Thu Oct 22 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.5-1
- Add scrollable display layout and compact resolution selection
- Set compact bar defaults and document personal shell overrides
- Stop installing personal dotfiles during desktop setup

* Thu Oct 22 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.4-1
- Route volume up, volume down and mute directly to the running shell
- Preserve held-key repeat, lock-screen bindings and routing-aware fallback for virtual outputs

* Thu Oct 22 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.3-1
- Move notification silencing to a header switch before search
- Show a compact snoozed-source popup only while snoozes are active
- Display remaining snooze time and support resuming individual sources or all notifications

* Thu Oct 22 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.2-4
- Keep all bundled commands in /usr/share/strata/bin and update privileged launch paths
- Remove browser installers and follow the system default browser
- Keep Stage and Mouse outside the bar and remove the standalone Microphone widget
- Purge removed plugin state and initialize fresh desktops with Lawson Night

* Tue Oct 20 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.2-3
- Scope RPM reuse to declared target inputs and extract build recipes

* Tue Oct 20 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.2-2
- Offer optional self-updating Zen installation with native profile migration

* Tue Oct 20 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.2-1
- Separate release versions from RPM versions and add selective package updates
- Build and reuse Ghostty, Zen, UWSM and lock authentication independently

* Tue Oct 20 2026 Strata Maintainers <maintainers@strata.dev> - 1:1.1.1-1
- Align the Strata package version with release 1.1.1

* Mon Oct 19 2026 Vu Dao Ngoc Hai <nameishai@users.noreply.github.com> - 1:1.0.1-1
- Release Strata 1.0.1 with source-built lock authentication
- Publish generated RPM repositories as release assets instead of tracking binaries

* Mon Oct 19 2026 Vu Dao Ngoc Hai <nameishai@users.noreply.github.com> - 1:1.0.0-1
- Release Strata 1.0.0 with the unified Quickshell desktop and greetd integration
