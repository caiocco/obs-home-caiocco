#
# spec file for package ddd
#
# Copyright (c) 2026 Boian Berberov
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 1.9)
# published by the Open Source Initiative.
#
# Based on home:bberberov:develop:Multi/ddd, modified for home:caiocco
# (GNU release tarball with signature check, -doc subpackage).
#

Name:           ddd
Version:        3.5.0
Release:        0
Summary:        Data Display Debugger, a graphical front end for GDB
License:        GPL-3.0-or-later AND LGPL-3.0-or-later
Group:          Development/Tools/Debuggers
URL:            https://www.gnu.org/software/ddd/
Source0:        https://ftp.gnu.org/gnu/%{name}/%{name}-%{version}.tar.gz
Source1:        https://ftp.gnu.org/gnu/%{name}/%{name}-%{version}.tar.gz.sig
# Michael J. Eager's key E887C942F9895E7703EB0AD490A0A77AD2D68C29 from
# https://ftp.gnu.org/gnu/gnu-keyring.gpg
Source2:        %{name}.keyring
# The release tarball lacks these files used by the manuals
Source3:        https://raw.githubusercontent.com/eickeler/DDD/DDD-%{version}-RELEASE/ddd/PICS/dddlogo34.jpg
Source4:        https://raw.githubusercontent.com/eickeler/DDD/DDD-%{version}-RELEASE/ddd/PICS/dddlogo35.jpg
Source5:        https://raw.githubusercontent.com/eickeler/DDD/DDD-%{version}-RELEASE/ddd/fdl-1.3.texi
# Install shared data in /usr/share/ddd instead of /usr/share/ddd-VERSION,
# and the docs in %%{_docdir}/ddd (from home:bberberov:develop:Multi)
Patch0:         ddd-paths.patch
BuildRequires:  autoconf >= 2.71
BuildRequires:  automake
BuildRequires:  bison
BuildRequires:  fdupes
BuildRequires:  flex
BuildRequires:  gcc-c++
BuildRequires:  gpg2
BuildRequires:  hicolor-icon-theme
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  motif-devel >= 2.3.4
BuildRequires:  ncurses-devel
BuildRequires:  perl
BuildRequires:  readline-devel
BuildRequires:  tinyxml2-devel
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(xpm)
# For the documentation
BuildRequires:  ghostscript
BuildRequires:  info
BuildRequires:  rgb
BuildRequires:  texinfo
BuildRequires:  transfig
Requires:       gdb
Recommends:     gnuplot
Recommends:     xfontsel
Suggests:       %{name}-doc = %{version}

%description
GNU DDD (Data Display Debugger) is a graphical front end for the
command-line debuggers GDB and CUDA-GDB.

* Interactive graphical data display (visualizing data structures as
  graphs)
* Source-level debugging with breakpoints, watchpoints and call stacks
* Support for multiple debuggers, with active development focused on
  GDB and CUDA-GDB

%package doc
Summary:        Manual of the Data Display Debugger in HTML, PDF and PostScript
Group:          Documentation/Other
BuildArch:      noarch

%description doc
This package contains the DDD manual and the DDD themes manual in HTML,
PDF and PostScript formats.

%prep
export GNUPGHOME=$(mktemp -d)
gpg --batch --quiet --import %{SOURCE2}
gpg --batch --verify %{SOURCE1} %{SOURCE0}
%autosetup -p1 -n %{name}-%{version}
cp -p %{SOURCE3} %{SOURCE4} ddd/PICS/
cp -p %{SOURCE5} ddd/
# config.texi is generated, make sure the docs wait for it
sed -i \
	-e 's@$(srcdir)/ddd.texi $(srcdir)/ddd-themes.texi@$(srcdir)/ddd.texi $(srcdir)/ddd-themes.texi $(srcdir)/config.texi@' \
	ddd/Makefile.am
# The desktop file is installed as ddd.desktop
sed -i 's@>org.gnu.ddd.desktop<@>ddd.desktop<@' metainfo/org.gnu.ddd.metainfo.xml

%build
autoreconf -fiv
%configure \
	--docdir=%{_docdir}/%{name} \
	--htmldir=%{_docdir}/%{name}/html \
	--pdfdir=%{_docdir}/%{name}/pdf \
	--with-termlib=ncurses \
	--with-readline \
	--with-x \
	--with-motif
# The HTML manual needs PICS/dddlogo.jpg, which is not shipped
test -e ddd/PICS/dddlogo.jpg || cp ddd/PICS/dddlogo35.jpg ddd/PICS/dddlogo.jpg
# Generated sources are not parallel safe
%make_build -C ddd -j1 progstuff
%make_build
%make_build -j1 html
%make_build pdf

%install
%make_install
install -D -m 0644 icons/%{name}.png %{buildroot}%{_datadir}/icons/hicolor/48x48/apps/%{name}.png
cp -a doc/html doc/*.pdf doc/*.ps %{buildroot}%{_docdir}/%{name}/
rm -f %{buildroot}%{_docdir}/%{name}/html/Makefile*
rm -f %{buildroot}%{_infodir}/dir
%fdupes %{buildroot}%{_datadir}

%files
%license doc/COPYING doc/COPYING.LESSER
%doc doc/NEWS doc/CREDITS
%{_docdir}/%{name}/ddd.info.txt
%{_bindir}/%{name}
%{_datadir}/%{name}/
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/48x48/apps/%{name}.png
%{_datadir}/metainfo/org.gnu.ddd.metainfo.xml
%{_datadir}/pixmaps/%{name}.png
%{_infodir}/ddd*
%{_mandir}/man1/ddd.1%{?ext_man}

%files doc
%{_docdir}/%{name}/html
%{_docdir}/%{name}/*.pdf
%{_docdir}/%{name}/*.ps

%changelog
