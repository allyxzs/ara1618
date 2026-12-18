.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1618 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1618 demo
grafico:
	./bin/ara1618 grafico assets/grafico.svg
serve:
	./bin/ara1618 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1618 grafico /tmp/ara1618-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1618-grafico-check.svg
	./bin/ara1618 demo > /dev/null
	./bin/ara1618 analyze exemplo/parede.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
