%global dist %{nil}

Name:           socrate-logos
Version:        1
Release:        1%{?dist}
Summary:        Socrate Linux icons and pictures
License:        MIT
URL:            http://sanrol-cloud.top/
BuildArch:      noarch
BuildRequires:  ImageMagick

Source0:        socrate-logo.png

Provides:       system-logos = %{version}-%{release}
Provides:       fedora-logos = %{version}-%{release}
Provides:       gnome-logos = %{version}-%{release}
Provides:       redhat-logos = %{version}-%{release}
Obsoletes:      fedora-logos < 999

%description
Socrate Linux branding images and desktop icons.

%install
install -d %{buildroot}%{_datadir}/pixmaps
install -m 644 %{SOURCE0} %{buildroot}%{_datadir}/pixmaps/socrate-logo.png
ln -sf socrate-logo.png %{buildroot}%{_datadir}/pixmaps/fedora-logo.png
ln -sf socrate-logo.png %{buildroot}%{_datadir}/pixmaps/system-logo.png

install -m 644 %{SOURCE0} %{buildroot}%{_datadir}/pixmaps/fedora-gdm-logo.png
install -m 644 %{SOURCE0} %{buildroot}%{_datadir}/pixmaps/system-logo-white.png

for size in 16 22 24 32 48 96 128 256; do
    for category in places apps; do
        dir="%{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/${category}"
        mkdir -p "${dir}"
        convert %{SOURCE0} -background none -gravity center \
            -extent ${size}x${size} \
            "${dir}/start-here.png"
        if [ "${category}" = "apps" ]; then
            convert %{SOURCE0} -background none -gravity center \
                -extent ${size}x${size} \
                "${dir}/socrate-logo-icon.png"
            ln -sf socrate-logo-icon.png "${dir}/fedora-logo-icon.png"
        fi
    done

    oxy="%{buildroot}%{_datadir}/icons/oxygen/${size}x${size}/places"
    mkdir -p "${oxy}"
    convert %{SOURCE0} -background none -gravity center \
        -extent ${size}x${size} \
        "${oxy}/start-here-kde-fedora.png"
done

plymouth_dir="%{buildroot}%{_datadir}/plymouth/themes/spinner"
mkdir -p "${plymouth_dir}"
convert %{SOURCE0} -resize 420x -background none \
    "${plymouth_dir}/watermark.png"

%post
/usr/bin/gtk-update-icon-cache -f %{_datadir}/icons/hicolor &>/dev/null || :

%postun
/usr/bin/gtk-update-icon-cache -f %{_datadir}/icons/hicolor &>/dev/null || :

%files
%{_datadir}/pixmaps/socrate-logo.png
%{_datadir}/pixmaps/fedora-logo.png
%{_datadir}/pixmaps/system-logo.png
%{_datadir}/pixmaps/fedora-gdm-logo.png
%{_datadir}/pixmaps/system-logo-white.png
%{_datadir}/icons/hicolor
%{_datadir}/icons/oxygen
%{_datadir}/plymouth/themes/spinner/watermark.png

%changelog
* Sat May 23 2026 Socrate Linux Project <admin@sanrol-cloud.top> - 1-1
- Initial Socrate Linux logos from project artwork
