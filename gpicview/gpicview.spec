#
# spec file for package gpicview
#
# Copyright (c) 2019 SUSE LINUX GmbH, Nuernberg, Germany.
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 1.9)
# published by the Open Source Initiative.

# Please submit bugfixes or comments via https://bugs.opensuse.org/
#


Name:           gpicview
Version:        0.3.1
Release:        0
Summary:        LXDE Photo Viewer
License:        GPL-2.0-only
Group:          Productivity/Graphics/Viewers
URL:            https://github.com/lxde/gpicview
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz
# PATCH-FIX-UPSTREAM gpicview-pr14-viewing-mode.patch gh#lxde/gpicview#14 -- fit the window to the image within the work area, counting toolbar and frame
Patch0:         %{name}-pr14-viewing-mode.patch
# PATCH-FIX-UPSTREAM gpicview-pr15-window-state-parent.patch gh#lxde/gpicview#15 -- chain up window-state events (GTK 3 builds only)
Patch1:         %{name}-pr15-window-state-parent.patch
# PATCH-FIX-UPSTREAM gpicview-pr16-animation-leaks.patch gh#lxde/gpicview#16 -- release the frames of animated images
Patch2:         %{name}-pr16-animation-leaks.patch
# PATCH-FIX-UPSTREAM gpicview-pr21-wayland-working-area.patch gh#lxde/gpicview#21 -- skip the X11 work area code on other GDK backends (supersedes gh#lxde/gpicview#12)
Patch3:         %{name}-pr21-wayland-working-area.patch
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  desktop-file-utils
BuildRequires:  gcc
BuildRequires:  gettext-tools
BuildRequires:  hicolor-icon-theme
BuildRequires:  intltool
BuildRequires:  libjpeg-devel
BuildRequires:  libtool
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(gtk+-2.0)
BuildRequires:  pkgconfig(x11)
Recommends:     %{name}-lang

%description
An extremely fast, lightweight, yet feature-rich photo viewer.
This software is part of the LXDE Desktop Environment.

%lang_package

%prep
%autosetup -p1

%build
# the tag tarball has no configure script; same steps as autogen.sh
mkdir -p m4
libtoolize -c --automake --force
intltoolize -c --automake --force
autoreconf -fi
%configure
%make_build V=1

%install
%make_install
%find_lang %{name}

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop

%files
%license COPYING
%doc AUTHORS NEWS README
%{_bindir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/%{name}/
%{_datadir}/icons/hicolor/48x48/apps/%{name}.png
%{_mandir}/man1/%{name}.1%{?ext_man}

%files lang -f %{name}.lang

%changelog
