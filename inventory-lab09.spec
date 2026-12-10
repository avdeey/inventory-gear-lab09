Name: inventory-lab09
Version: 1.0
Release: alt1
Summary: Localized inventory demonstration
License: GPL-2.0-or-later
Group: Development/Other
Packager: Avdeeva <avdeeva@altlinux.org>
Source0: inventory-lab09-%version.tar
BuildRequires: autoconf
BuildRequires: automake
BuildRequires: gcc
BuildRequires: gettext-tools
BuildRequires: glibc-devel
BuildRequires: make

%description
Small inventory program demonstrating gettext localization and plural forms.

%def_enable summary

%prep
%setup -q

%build
%autoreconf
%configure %{subst_enable summary}
%make_build

%check
%make_build check

%install
%makeinstall_std

%files
%_bindir/inventory-lab09
%_datadir/locale/*/LC_MESSAGES/inventory-lab09.mo

%changelog
* Thu Dec 10 2026 Avdeeva <avdeeva@altlinux.org> 1.0-alt1
- Initial localized build.
