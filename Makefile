.PHONY: all clean run

all: run

env:
	python3 -m venv env
	./env/bin/python3 -m pip install -r requirements.txt

run: env
	./env/bin/python3 app.py

clean:
	find . -iname __pycache__ -type d | xargs rm -fr
