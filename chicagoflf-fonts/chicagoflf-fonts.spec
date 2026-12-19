#
# spec file for package chicagoflf-fonts
#
# To the extent possible under law, the person who associated CC0 with
# this spec file has waived all copyright and related or neighboring rights
# to this spec file.
#
# You should have received a copy of the CC0 legalcode along with this
# work.  If not, see <http://creativecommons.org/publicdomain/zero/1.0/>.
#
# Source0 is Font Library's only upload of the family (2015-01-05). The
# name table has no version string; head.fontRevision is 2.1 (README
# documents 2.0, the Unicode remap; 2.1 adds Greek/Coptic/Old Italic
# homoglyphs).
#

Name:           chicagoflf-fonts
Version:        2.1
Release:        0
Summary:        Public domain revival of the classic Macintosh Chicago font
License:        SUSE-Public-Domain
Group:          System/X11/Fonts
URL:            https://fontlibrary.org/en/font/chicagoflf
Source0:        https://fontlibrary.org/assets/downloads/chicagoflf/a2e4a3d14e40fa7076a0a1bc06f3de43/chicagoflf.zip
BuildRequires:  fontpackages-devel
BuildRequires:  unzip
BuildArch:      noarch
%reconfigure_fonts_prereq

%description
ChicagoFLF is a TrueType font in the style of Chicago, the system font of
the classic Macintosh (System 1 to 7). Robin Casady drew it for Casady &
Greene and placed it in the public domain in 2014. This version moves the
symbols to their proper Unicode positions and merges in the symbols of
CheckboxFLF, without changing the letter outlines.

%prep
%setup -q -n chicago

%build

%install
install -Dpm 0644 ChicagoFLF.ttf %{buildroot}%{_ttfontsdir}/ChicagoFLF.ttf

%reconfigure_fonts_scriptlets

%files
%license README.ChicagoFLF
%doc ChicagoFLF.pdf
%dir %{_ttfontsdir}
%{_ttfontsdir}/ChicagoFLF.ttf

%changelog
