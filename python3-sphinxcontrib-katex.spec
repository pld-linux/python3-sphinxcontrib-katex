#
# Conditional build:
%bcond_with	doc	# Sphinx documentation (requires module already installed)
%bcond_with	tests	# unit tests (FIXME: fails to import module without installed package)

Summary:	Sphinx extension for rendering math in HTML pages
Summary(pl.UTF-8):	Rozszerzenie Sphinksa do renderowania wzorów matematycznych na stronach HTML
Name:		python3-sphinxcontrib-katex
Version:	0.9.11
Release:	1
License:	MIT
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/sphinxcontrib-katex/
Source0:	https://files.pythonhosted.org/packages/source/s/sphinxcontrib-katex/sphinxcontrib_katex-%{version}.tar.gz
# Source0-md5:	7883574d79546aeab2f69a85ff397fdf
URL:		https://pypi.org/project/sphinxcontrib-katex/
BuildRequires:	python3-build
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.9
BuildRequires:	python3-setuptools >= 1:45
%if %{with tests}
BuildRequires:	python3-pytest
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
%if %{with doc}
BuildRequires:	python3-insipid_sphinx_theme
BuildRequires:	python3-sphinxcontrib-katex
BuildRequires:	sphinx-pdg-3 >= 1.8
%endif
Requires:	python3-modules >= 1:3.9
Requires:	python3-sphinxcontrib
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The extension uses KaTeX for rendering of math in HTML pages. It is
designed as a replacement for the built-in extension
sphinx.ext.mathjax, which uses MathJax for rendering.

%description -l pl.UTF-8
To rozszerzenie wykorzystuje KaTeX do renderowania wzorów
matematycznych na stronach HTML. Zostało zaprojektowane jako zamiennik
wbudowanego rozszerzenia sphinx.ext.mathjax, które wykorzystuje do
renderowania biblioteki MathJax.

%package apidocs
Summary:	API documentation for Python sphinxcontrib-katex module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona sphinxcontrib-katex
Group:		Documentation

%description apidocs
API documentation for Python sphinxcontrib-katex module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona sphinxcontrib-katex.

%prep
%setup -q -n sphinxcontrib_katex-%{version}

%build
%py3_build_pyproject

%if %{with tests}
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
PYTHONPATH=$(pwd) \
%{__python3} -m pytest tests
%endif

%if %{with doc}
PYTHONPATH=$(pwd) \
sphinx-build-3 -b html docs docs/_build/html
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

# remove junk
%{__rm} -r $RPM_BUILD_ROOT%{py3_sitescriptdir}/{docs,tests}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGELOG.rst LICENSE README.rst
%{py3_sitescriptdir}/sphinxcontrib/auto-render.min.js
%{py3_sitescriptdir}/sphinxcontrib/katex.py
%{py3_sitescriptdir}/sphinxcontrib/katex-math.css
%{py3_sitescriptdir}/sphinxcontrib/katex-server.js
%{py3_sitescriptdir}/sphinxcontrib/katex.min.js
%{py3_sitescriptdir}/sphinxcontrib/__pycache__/katex.cpython-*.py[co]
%{py3_sitescriptdir}/sphinxcontrib_katex-%{version}.dist-info

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc docs/_build/html/{_static,*.html,*.js}
%endif
