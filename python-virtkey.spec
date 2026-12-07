Summary:	Python extension for emulating keypresses and getting current keyboard layout
Name:		python-virtkey
Version:	0.63.0
Release:	1
Group:		Development/Python
License:	LGPLv3+
Url:		https://launchpad.net/virtkey
Source0:	https://launchpad.net/virtkey/0.63/0.63.0/+download/virtkey-%{version}.tar.gz
BuildRequires:	pkgconfig(glib-2.0)
BuildRequires:	pkgconfig(gdk-2.0)
BuildRequires:	pkgconfig(python)
BuildRequires:	pkgconfig(x11)
BuildRequires:	pkgconfig(xkbfile)
BuildRequires:	pkgconfig(xtst)
BuildRequires:	python%{pyver}dist(setuptools)

%description
Python-virtkey is a python extension for emulating keypresses and getting
current keyboard layout.

%prep
%setup -q -n virtkey-%{version}
# distutils is gone from Python 3.12 onwards.
sed -i 's/from distutils.core import setup/from setuptools import setup/' setup.py
sed -i 's/from distutils.extension import Extension/from setuptools import Extension/' setup.py

%build
CFLAGS="%{optflags}" %py_build

%install
%py_install

%files
%doc README NEWS AUTHORS
%license COPYING COPYING.LESSER
%{python_sitearch}/virtkey*.so
%{python_sitearch}/virtkey-%{version}*.egg-info
