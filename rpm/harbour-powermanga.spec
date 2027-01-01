Name:       harbour-powermanga
Summary:    Arcade shoot 'em up
Version:    0.1.0
Release:    1
License:    GPL-3.0-or-later
URL:        https://github.com/brunonymous/Powermanga
Source0:    %{name}-%{version}.tar.bz2
# SDL2 runtime dependency is added automatically from the linked .so.
BuildRequires:  cmake >= 3.1
BuildRequires:  pkgconfig(sdl2)
BuildRequires:  pkgconfig(SDL2_mixer)
BuildRequires:  desktop-file-utils

%description
Powermanga is a fast vertical shoot 'em up: 60 enemies, meteors, many weapons,
power-ups and end-of-level bosses. SDL2 port for Sailfish OS / the Commodore
Callback 8020. Original game by TLK Games (Bruno Ethvignot), GPL-3.0.

%prep
%setup -q -n %{name}-%{version}

%build
mkdir -p build
cd build
cmake -DCMAKE_BUILD_TYPE=Release \
      -DPOWERMANGA_SDL=ON -DPOWERMANGA_SDL2=ON -DUSE_SDLMIXER=ON ..
make %{?_smp_mflags}

%install
rm -rf %{buildroot}
# executable
install -D -m 755 build/powermanga %{buildroot}%{_bindir}/%{name}
# game data: the binary (PREFIX=/usr) looks under /usr/share/games/powermanga/
for d in data graphics texts sounds; do
    find "$d" -type f -print0 | while IFS= read -r -d '' f; do
        install -D -m 644 "$f" "%{buildroot}/usr/share/games/powermanga/$f"
    done
done
# empty XCompose file (see XCOMPOSEFILE in display_sdl2.c) to avoid an
# SDL2/Wayland NULL-compose-table crash on locales without XCompose data
install -D -m 644 sailfish/Compose %{buildroot}/usr/share/games/powermanga/Compose
# launcher + icons
install -D -m 644 %{name}.desktop %{buildroot}%{_datadir}/applications/%{name}.desktop
for s in 86 108 128 172; do
    install -D -m 644 icons/${s}x${s}/%{name}.png \
        %{buildroot}%{_datadir}/icons/hicolor/${s}x${s}/apps/%{name}.png
done

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
/usr/share/games/powermanga
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/*/apps/%{name}.png
%license COPYING
