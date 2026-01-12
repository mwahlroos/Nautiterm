Name:           nautiterm
Version:        0 #version handled by packit
Release:        %autorelease
Summary:        Open a terminal of your choice from Nautilus

License:        GPL-3.0-or-later
# Update this to your new repo location
URL:            https://github.com/xariann-pkg/Nautiterm
Source0:        %{url}/archive/%{version}/%{name}-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  python3-devel
Requires:       nautilus-python
Requires:       python3-pyyaml

%description
Nautilus Python extension that adds an “Open Terminal Here” menu 
entry and lets you configure which terminal emulator to use. 

%prep
# Check your tarball structure. GitHub archives usually look like 
# {repo_name}-{version} or {repo_name}-{commit}
%autosetup -n Nautiterm-%{version}

%build
# Nothing to build for this Python extension

%install
mkdir -p %{buildroot}%{_datadir}/nautilus-python/extensions
install -m 0644 src/nautiterm/open_terminal.py \
    %{buildroot}%{_datadir}/nautilus-python/extensions/open_terminal.py 

%files
%{_datadir}/nautilus-python/extensions/open_terminal.py 

%changelog
%autochangelog
