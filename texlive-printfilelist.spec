%global tl_name printfilelist
%global tl_revision 79315

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1.0
Release:	%{tl_revision}.1
Summary:	Print a list of the files used by the current document
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/printfilelist
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/printfilelist.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/printfilelist.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/printfilelist.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides two commands for inspecting the files used by the
current document. \printfilelist lists the files together with their
version information, with an optional name filter and a starred form
that produces a compact, comma-separated inline list. \ispackageloaded
reports whether a given package is loaded, and its version if so. The
package requires nothing beyond the LaTeX kernel.

