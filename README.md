Obsidian from Notion
====================

This app is designed to assist [Notion] users who'd like to move their notes over to [Obsidian].

For the moment it should be considered a work-in-progress.

[Notion]: https://notion.so
[Obsidian]: https://obsidian.md

Development
-----------

To get the dependencies installed and the tests running, you'll need to create a Virtual Environment:

```sh
python -m venv .venv
source .venv/bin/activate
```

We're using `pip-tools` to install the dependencies, which you can install like this:

```sh
pip install pip-tools
```

Now we can use it to install the required packages:

```sh
pip-sync requirements.txt dev-requirements.txt
```

We're using the following tools: [flake8] (a linter); [blue] (a code formatter); [mypy] (the type checker); and [pytest] (the test runner).

They're run in sequence by the test script:

```sh
./test
```

[flake8]: https://flake8.pycqa.org/
[blue]: https://pypi.org/project/blue/
[mypy]: https://mypy-lang.org/
[pytest]: https://pytest.org/
