build:
	rm -rf build
	uv pip install --python-platform aarch64-manylinux2014 --python-version 3.13 \
	  --only-binary=:all: --target build/package -r requirements.txt
	$(PY) scripts/package.py $(SRC)
