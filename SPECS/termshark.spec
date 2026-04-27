%ifarch aarch64
%global gohostarch      arm64
%else
%global gohostarch      amd64
%endif

%global debug_package   %{nil}

Name:           termshark
Version:        2.4.0
Release:        1%{?dist}
Summary:        Terminal UI for network packet analysis using Wireshark
Summary(ru):    Терминальный интерфейс для анализа сетевого трафика с использованием Wireshark
License:        MIT
URL:            https://github.com/gcla/termshark
Source0:        https://github.com/gcla/termshark/archive/refs/tags/v%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  git
BuildRequires:  go
BuildRequires:  libpcap-devel
BuildRequires:  wireshark-devel

Requires:       libpcap
Requires:       wireshark

%description
Termshark is a terminal user interface for Wireshark that allows analyzing
network traffic directly from the command line. It provides tools for filtering,
inspecting, and analyzing packets, making it useful for network administrators
and security specialists.

%description -l ru
Termshark — терминальный пользовательский интерфейс для Wireshark, позволяющий
анализировать сетевой трафик непосредственно из командной строки. Он
предоставляет инструменты для фильтрации, инспектирования и анализа пакетов, что
полезно для сетевых администраторов и специалистов по безопасности.

%prep
%autosetup -p1 -n %{name}-%{version}

%build
export GO111MODULE=on
export GOPROXY=https://proxy.golang.org,direct

# Обычно termshark использует cgo (pcap/wireshark), так что лучше явно:
export CGO_ENABLED=1

# Собираем ровно один main-пакет -> гарантированно получаем бинарник
go build -v -trimpath -o %{name} ./cmd/termshark

%install
install -m 0755 -d %{buildroot}%{_bindir}
install -Dpm0755 %{name} %{buildroot}%{_bindir}/%{name}


%files
%defattr(-,root,root,-)
%{_bindir}/%{name}

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 2.4.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
