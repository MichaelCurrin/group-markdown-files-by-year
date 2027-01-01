SHELL = /bin/bash


default: install

all: install test

h help:
	@grep '^[a-z]' Makefile

install:
	poetry install --no-root

test:
	poetry run pytest
