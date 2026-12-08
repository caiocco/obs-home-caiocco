#
# spec file for package netbird-respect-preset
#
# To the extent possible under law, the person who associated CC0 with
# this spec file has waived all copyright and related or neighboring rights
# to this spec file.
#
# You should have received a copy of the CC0 legalcode along with this
# work.  If not, see <http://creativecommons.org/publicdomain/zero/1.0/>.
#

%define statefile /run/%{name}.state
Name:           netbird-respect-preset
Version:        1.0
Release:        0
Summary:        Keep netbird.service enabled/disabled state across NetBird updates
License:        CC0-1.0
Group:          System/Base
URL:            https://build.opensuse.org/package/show/home:caiocco/netbird-respect-preset
Source0:        README.SUSE
Requires:       systemd
BuildArch:      noarch

%description
The NetBird client RPM (pkgs.netbird.io) enables and starts
netbird.service in its %%post on every install and upgrade, ignoring
systemd presets and the administrator's previous choice.

This package adds RPM triggers on netbird that save the service state
before NetBird is installed or upgraded and restore it afterwards. On a
first install, the systemd preset decides.

%prep
cp %{SOURCE0} .

%build

%install

%triggerprein -- netbird
# Runs before netbird's %%pre: remember the current state.
if [ -e /etc/systemd/system/netbird.service ] || [ -e /usr/lib/systemd/system/netbird.service ] || [ -e /lib/systemd/system/netbird.service ]; then
    if systemctl -q is-enabled netbird.service 2>/dev/null; then e=enabled; else e=disabled; fi
    if systemctl -q is-active netbird.service 2>/dev/null; then a=active; else a=inactive; fi
    echo "$e $a" > %{statefile}
else
    echo "preset" > %{statefile}
fi
:

%triggerin -- netbird
# Runs after netbird's %%post, which always enables and starts the service.
[ -f %{statefile} ] || exit 0
read -r e a < %{statefile}
rm -f %{statefile}
if [ "$e" = "preset" ]; then
    systemctl preset netbird.service >/dev/null 2>&1 || :
    if systemctl -q is-enabled netbird.service 2>/dev/null; then a=active; else a=inactive; fi
elif [ "$e" = "disabled" ]; then
    systemctl -q disable netbird.service 2>/dev/null || :
fi
if [ "$a" = "inactive" ] && [ -d /run/systemd/system ]; then
    systemctl -q stop netbird.service 2>/dev/null || :
fi
:

%files
%doc README.SUSE

%changelog
