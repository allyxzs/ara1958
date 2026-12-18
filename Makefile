.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1958 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1958 demo
grafico:
	./bin/ara1958 grafico assets/grafico.svg
serve:
	./bin/ara1958 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1958 grafico /tmp/ara1958-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1958-grafico-check.svg
	./bin/ara1958 demo > /dev/null
	./bin/ara1958 blend exemplo/blend.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
