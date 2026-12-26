-include .env
export

SRC ?= solution
PY := .venv/bin/python
TF := terraform -chdir=terraform
TF_VARS = -var region=$(AWS_REGION) -var model_id=$(MODEL_ID) \
	-var base_model_id=$(BASE_MODEL_ID)

.PHONY: setup build deploy test demo evaluate destroy

setup:
	python3.13 -m venv .venv
	$(PY) -m pip install -q -r requirements-dev.txt
	test -f .env || cp .env.example .env

build:
	rm -rf build && mkdir -p build
	$(PY) -m pip install -q -r requirements.txt -t build
	cp $(SRC)/*.py build/
	cp -r data build/data

deploy: build
	$(TF) init -input=false
	$(TF) apply $(TF_VARS)

test:
	SRC=$(SRC) $(PY) -m pytest -q tests

demo:
	$(PY) scripts/demo.py

evaluate:
	$(PY) scripts/evaluate.py

destroy: build
	$(TF) destroy $(TF_VARS)
