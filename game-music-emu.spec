%define major	0
%define libname	%mklibname gme %{major}
%define devname	%mklibname -d gme

Summary:	Game Music Emulators library
Name:		game-music-emu
Version:		0.6.5
Release:		1
License:	LGPLv2+
Group:	Sound
Url:		https://github.com/libgme/game-music-emu/
Source0:	https://github.com/libgme/game-music-emu/archive/%{version}/%{name}-%{version}.tar.gz
BuildRequires:		cmake
BuildRequires:		make

%description
This is a collection of video game music file emulators that supports a
variety of formats and systems.

#-----------------------------------------------------------------------------

%package -n %{libname}
Summary:	Game Music Emulators library
Group:		System/Libraries

%description -n %{libname}
This is a collection of video game music file emulators that supports a
variety of formats and systems.
This package contains the main library for %{name}.

%files -n %{libname}
%{_libdir}/libgme.so.%{major}*

#-----------------------------------------------------------------------------

%package -n %{devname}
Summary:	Game Music Emulators development library
Group:		Development/C++
Requires:	%{libname} = %{version}-%{release}
Provides:	libgme-devel = %{version}-%{release}

%description -n %{devname}
This is a collection of video game music file emulators that supports a
variety of formats and systems.
This package contains the files needed to develop against %{libname}.

%files -n %{devname}
%doc readme.txt gme.txt changes.txt design.txt
%{_libdir}/libgme.so
%_includedir/gme
%{_libdir}/pkgconfig/libgme.pc

#-----------------------------------------------------------------------------

%prep
%autosetup -p1

# Fix EOL
sed -i 's/\r$//' changes.txt
sed -i 's/\r$//' design.txt
sed -i 's/\r$//' gme.txt
sed -i 's/\r$//' readme.txt


%build
%cmake
%make_build


%install
%make_install -C build

rm -f %{buildroot}/usr/lib64/libgme.a
