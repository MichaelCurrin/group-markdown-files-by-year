SHELL = /bin/bash


default: install

all: install test build

h help:
	@grep '^[a-z]' Makefile

install:
	poetry install --no-root

install-g:
	pipx install .

test:
	poetry run pytest

build:
	poetry build
