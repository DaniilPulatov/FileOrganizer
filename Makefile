run:
	python3 main.py

install:
	pip install pyinstaller

.PHONY: build
build:
	pyinstaller --onefile main.py

rename:
	pyinstaller main.spec
