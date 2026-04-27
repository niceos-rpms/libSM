%bcond_with     32bit

Name:           libSM
Version:        1.2.6
Release:        1%{?dist}
Summary:        Library for X11 session management
Summary(ru):    Библиотека для управления сеансами X11
License:        MIT AND MIT-open-group
URL:            http://www.x.org
Source0:        https://www.x.org/pub/individual/lib/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libICE-devel
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  xmlto
BuildRequires:  xorg-x11-proto-devel
BuildRequires:  xorg-x11-util-macros
BuildRequires:  xorg-x11-xtrans-devel >= 1.0.3-4

%description
libSM provides the X11 Session Management (SM) protocol implementation. It
allows applications to communicate with a session manager to save and restore
session state, and is required by many X11 applications.

%description -l ru
libSM предоставляет реализацию протокола управления сеансами X11 (Session
Management). Библиотека позволяет приложениям взаимодействовать с менеджером
сеансов для сохранения и восстановления состояния и необходима для работы многих
X11-приложений.

%package devel
Summary:        Development files for libSM library
Summary(ru):    Разработка приложений с использованием библиотеки libSM
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains header files and development libraries
required to build applications that use libSM.

%description -l ru -n %{name}-devel
Подпакет %{name}-devel содержит заголовочные файлы и библиотеки разработки,
необходимые для сборки приложений, использующих libSM.

%if %{with 32bit}
%package_32bit
%endif

%prep
%setup -q

%build
autoreconf -v --install --force

mkdir -pv build64
pushd build64
%configure64 --disable-static
make %{_smp_mflags}
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 --disable-static
make %{_smp_mflags}
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

find %{buildroot} -name '*.la' -delete

rm -rf %{buildroot}%{_docdir}

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig


%files
%doc AUTHORS COPYING ChangeLog
%{_libdir}/libSM.so.6
%{_libdir}/libSM.so.6.*

%files devel
%dir %{_includedir}/X11/SM
%{_includedir}/X11/SM/SM.h
%{_includedir}/X11/SM/SMlib.h
%{_includedir}/X11/SM/SMproto.h
%{_libdir}/libSM.so
%{_libdir}/pkgconfig/sm.pc

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.2.6-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
