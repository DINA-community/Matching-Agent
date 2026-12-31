# Minimal Makefile for Sphinx documentation
#
# Use: make html
# This Makefile uses `uv` to run the Sphinx build with the dev dependency group.

SPHINXOPTS    =
SPHINXBUILD   = uv run --group dev sphinx-build
SOURCEDIR     = ./docs
BUILDDIR      = ./docs/_build

.PHONY: help clean docs submodules-dev

help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS)

clean:
	rm -rf "$(BUILDDIR)"
	rm -rf "$(SOURCEDIR)/_autosummary"

docs:
	@JWT_SECRET_KEY="$$(openssl rand -hex 32)" $(SPHINXBUILD) -b html $(SOURCEDIR) $(BUILDDIR)/html


submodules-dev:
	@python3 scripts/sync_submodules.py