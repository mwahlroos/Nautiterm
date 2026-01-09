Name:           nautiterm
Version:        1.0
Release:        %autorelease
Summary:        Open a terminal of your choice from Nautilus

License:        GPL-3.0-or-later
URL:            https://github.com/mwahlroos/Nautiterm
Source0:        %{url}/archive/%{version}/%{name}-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  python3-devel
Requires:       nautilus-python
Requires:       python3-pyyaml

%description
Nautilus Python extension that adds an “Open Terminal Here” menu 
entry and lets you configure which terminal emulator to use. 

%prep
# -n ensures the build looks into the directory created by the GitHub tag
%autosetup -n Nautiterm-%{version}

%build
# Nothing to build for this Python extension

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}%{_datadir}/nautilus-python/extensions
install -m 0644 src/nautiterm/open_terminal.py \
    %{buildroot}%{_datadir}/nautilus-python/extensions/open_terminal.py 

%files
%{_datadir}/nautilus-python/extensions/open_terminal.py 

%changelog
%autochangelog
