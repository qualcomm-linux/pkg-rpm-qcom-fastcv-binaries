%global debug_package %{nil}

# The DSP libraries are Hexagon ELF objects. Their DT_NEEDED entries (libc.so,
# libgcc.so, ...) refer to the DSP runtime, not to host libraries, so rpm must
# not turn them into host Requires/Provides.
%global __requires_exclude_from ^(%{_libdir}|%{_datadir})/.*dsp/.*$
%global __provides_exclude_from ^(%{_libdir}|%{_datadir})/.*dsp/.*$

Name:           qcom-fastcv-binaries
Version:        1.8.12
Release:        1%{?dist}
Summary:        Qualcomm FastCV - DSP binaries and optimized CV library
License:        LicenseRef-Qualcomm-nologin-binaries
URL:            https://www.qualcomm.com/developer/software/qualcomm-fastcv-sdk
Source0:        https://qartifactory-edge.qualcomm.com/artifactory/qsc_releases/software/chip/component/computervision-fastcv.qclinux.0.1/261117/prebuilt_trixie/qcom-fastcv-binaries_1.8.12_arm64.tar.gz

ExclusiveArch:  aarch64

%description
Qualcomm FastCV offers an optimized computer vision (CV) library
which frequently used vision processing functions and is designed
to take advantage of Hexagon DSPs.

This package contains binaries for Hexagon DSPs.

%package -n libfastcvopt1
Summary:        Qualcomm FastCV - shared libraries
Requires:       glib2
Requires:       fastrpc

%description -n libfastcvopt1
Qualcomm FastCV offers an optimized computer vision (CV) library
which frequently used vision processing functions and is designed
to take advantage of Hexagon DSPs.

This package contains shared libraries for the host system.

%package -n libfastcvopt-devel
Summary:        Qualcomm FastCV - development files
Requires:       libfastcvopt1 = %{version}-%{release}

%description -n libfastcvopt-devel
Qualcomm FastCV offers an optimized computer vision (CV) library
which frequently used vision processing functions and is designed
to take advantage of Hexagon DSPs.

This package contains the development files.

%package utils
Summary:        Qualcomm FastCV - utilities
Requires:       libfastcvopt1 = %{version}-%{release}

%description utils
Qualcomm FastCV offers an optimized computer vision (CV) library
which frequently used vision processing functions and is designed
to take advantage of Hexagon DSPs.

This package contains a test utility.

%prep
%autosetup -p1 -n qcom-fastcv-binaries-%{version}

%build
# Prebuilt binaries — no compilation step required.

%install
# DSP binaries (qcom-fastcv-binaries)
install -d %{buildroot}%{_datadir}/hexagon-dsp
cp -a qcom-fastcv-binaries1/arm64/usr/share/hexagon-dsp/. %{buildroot}%{_datadir}/hexagon-dsp/

# Shared libraries (libfastcvopt1)
install -d %{buildroot}%{_libdir}
install -d %{buildroot}%{_libdir}/fastcv
install -m 0755 qcom-fastcv-binaries1/arm64/usr/lib/aarch64-linux-gnu/libfastcvopt.so.1.8.0 %{buildroot}%{_libdir}/libfastcvopt.so.1.8.0
ln -s libfastcvopt.so.1.8.0 %{buildroot}%{_libdir}/libfastcvopt.so.1
install -m 0755 qcom-fastcv-binaries1/arm64/usr/lib/aarch64-linux-gnu/fastcv/libfastcvdsp_stub.so.1.8.0 %{buildroot}%{_libdir}/fastcv/libfastcvdsp_stub.so.1.8.0
ln -s libfastcvdsp_stub.so.1.8.0 %{buildroot}%{_libdir}/fastcv/libfastcvdsp_stub.so.1

# Development headers and unversioned .so symlinks (libfastcvopt-devel)
install -d %{buildroot}%{_includedir}/fastcv
cp -a qcom-fastcv-binaries-dev/arm64/usr/include/fastcv/. %{buildroot}%{_includedir}/fastcv/
ln -s libfastcvopt.so.1.8.0 %{buildroot}%{_libdir}/libfastcvopt.so
ln -s libfastcvdsp_stub.so.1.8.0 %{buildroot}%{_libdir}/fastcv/libfastcvdsp_stub.so
install -d %{buildroot}%{_libdir}/pkgconfig
cp -a qcom-fastcv-binaries-dev/arm64/usr/lib/aarch64-linux-gnu/pkgconfig/. %{buildroot}%{_libdir}/pkgconfig/

# Utility binary (qcom-fastcv-utils)
install -d %{buildroot}%{_bindir}
install -m 0755 qcom-fastcv-binaries1/arm64/usr/bin/fastcv_simple_test64 %{buildroot}%{_bindir}/fastcv_simple_test64

find %{buildroot} -name '*.la' -delete

%files
%license LICENSE.qcom-2
%{_datadir}/hexagon-dsp/

%files -n libfastcvopt1
%license LICENSE.qcom-2
%{_libdir}/libfastcvopt.so.1
%{_libdir}/libfastcvopt.so.1.8.0
%{_libdir}/fastcv/libfastcvdsp_stub.so.1
%{_libdir}/fastcv/libfastcvdsp_stub.so.1.8.0

%files -n libfastcvopt-devel
%license LICENSE.qcom-2
%{_includedir}/fastcv/
%{_libdir}/libfastcvopt.so
%{_libdir}/fastcv/libfastcvdsp_stub.so
%{_libdir}/pkgconfig/

%files utils
%license LICENSE.qcom-2
%{_bindir}/fastcv_simple_test64

%changelog
* Mon Nov 23 2026 Sandeep Singh <sasingh@qti.qualcomm.com> - 1.8.12-1
- Update the DSP libs installation path from libdir to datadir
  (/usr/share/hexagon-dsp).
- Drop the legacy /usr/lib/dsp/cdsp/cv (Kailua) DSP libs.

* Fri Nov 13 2026 Pulkit Singh Tak <ptak@qti.qualcomm.com> - 1.8.10-2
- Exclude DSP binaries from automatic RPM dependency generation.

* Wed Sep 30 2026 Pulkit Singh Tak <ptak@qti.qualcomm.com> - 1.8.10-1
- Move libfastcvdsp_stub.so to the private library directory.
- Fix KLT module failure on CDSP for Shikra.

* Thu Sep 24 2026 Pulkit Singh Tak <ptak@qti.qualcomm.com> - 1.8.9-2
- Add rules to install License file .

* Thu Aug 13 2026 Pulkit Singh Tak <ptak@qti.qualcomm.com> - 1.8.9-1
- Initial RPM packaging of qcom-fastcv-binaries prebuilt libraries version 1.8.9
