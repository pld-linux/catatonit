Summary:	Container init that is so simple it's effectively brain-dead
Name:		catatonit
Version:	0.2.1
Release:	1
License:	GPL v2+
Group:		Applications/System
Source0:	https://github.com/openSUSE/catatonit/releases/download/v%{version}/%{name}.tar.xz?/%{name}-%{version}.tar.xz
# Source0-md5:	aa67b42750412bf4f3019b7e62145534
URL:		https://github.com/openSUSE/catatonit
BuildRequires:	autoconf >= 2.69
BuildRequires:	automake
BuildRequires:	glibc-static
BuildRequires:	libtool >= 2:2.4.2
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
A container init that is so simple it's effectively brain-dead.

%prep
%setup -q

%build
%{__libtoolize}
%{__aclocal}
%{__autoconf}
%{__automake}
%configure

%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGELOG.md MAINTAINERS README.md
%attr(755,root,root) %{_bindir}/catatonit
