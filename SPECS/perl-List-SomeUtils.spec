Name:           perl-List-SomeUtils
Version:        0.59
Release:        1%{?dist}
BuildArch:      noarch

Summary:        Provide the stuff missing in List::Util
Summary(ru):    Утилиты для списков поверх List::Util

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/List-SomeUtils
Source0:        https://cpan.metacpan.org/authors/id/D/DR/DROLSKY/List-SomeUtils-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  coreutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::HasCompiler) >= 0.014
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76

BuildRequires:  perl(lib)
BuildRequires:  perl(strict)
BuildRequires:  perl(Text::ParseWords)
BuildRequires:  perl(warnings)

BuildRequires:  perl(Carp)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(List::Util)
BuildRequires:  perl(Module::Implementation) >= 0.04
BuildRequires:  perl(vars)

BuildRequires:  perl(base)
BuildRequires:  perl(Config)
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(overload)
BuildRequires:  perl(Scalar::Util)
BuildRequires:  perl(Storable)
BuildRequires:  perl(Test::Builder::Module)
BuildRequires:  perl(Test::LeakTrace)
BuildRequires:  perl(Test::More) >= 0.96
BuildRequires:  perl(Tie::Array)

Requires:       perl(Carp)

# RU: Фильтрация тестовых/приватных модулей из подпакета tests, чтобы не засорять Provides/Requires.
# EN: Filter test/private modules from the tests subpackage to avoid noisy Provides/Requires.
%global __provides_exclude_from %{?__provides_exclude_from:%__provides_exclude_from|}^%{_libexecdir}
%global __requires_exclude %{?__requires_exclude:%__requires_exclude|}^perl\\(LSU::Test::.*\\)
%global __requires_exclude %{__requires_exclude}|^perl\\(Test::LSU\\)

%description
List::SomeUtils provides some trivial but commonly needed functionality on lists
which is not going to go into List::Util.

%description -l ru
List::SomeUtils предоставляет ряд простых, но часто необходимых операций над
списками, которые по разным причинам не включаются в List::Util.

%package tests
Summary:        Tests for %{name}
Summary(ru):    Тесты для %{name}
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       perl(Test::LeakTrace)
Requires:       perl-Test-Harness

%description -n %{name}-tests
Test suite shipped with %{name}. Run it with "%{_libexecdir}/%{name}/test".
This is split out to keep the main package lightweight.

%description -l ru -n %{name}-tests
Набор тестов из исходников %{name}. Запуск: "%{_libexecdir}/%{name}/test".
Тесты вынесены в отдельный подпакет, чтобы базовая установка оставалась лёгкой.

%prep
%autosetup -n List-SomeUtils-%{version}

# RU: Удаляем bundled inc/, чтобы сборка опиралась на репозиторные зависимости, а не на встроенные копии апстрима.
# EN: Remove bundled inc/ so the build relies on packaged dependencies rather than upstream vendoring.
rm -rf inc
perl -i -ne 'print $_ unless m{^inc/}' MANIFEST

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
rm -rf %{buildroot}
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

# RU: Установка тестов в подпакет tests.
# EN: Install tests into the tests subpackage.
mkdir -p %{buildroot}%{_libexecdir}/%{name}
cp -a t %{buildroot}%{_libexecdir}/%{name}

cat > %{buildroot}%{_libexecdir}/%{name}/test << 'EOF'
#!/bin/sh
set -e
cd "$(dirname "$0")"
NPROC="$(getconf _NPROCESSORS_ONLN 2>/dev/null || echo 1)"
exec prove -I . -j "${NPROC}"
EOF
chmod +x %{buildroot}%{_libexecdir}/%{name}/test

%check
NPROC="$(getconf _NPROCESSORS_ONLN 2>/dev/null || echo 1)"
export HARNESS_OPTIONS="j${NPROC}"
%{__make} test

%files -f %{name}.files
%license LICENSE
%doc Changes README.md

%files tests
%{_libexecdir}/%{name}

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.59-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
