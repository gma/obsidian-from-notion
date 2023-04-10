Obsidian from Notion
====================

This app is designed to assist [Notion] users who'd like to move their notes over to [Obsidian].

For the moment it should be considered a work-in-progress. You can see how close to "ready" it is on the [project page].

[Notion]: https://notion.so
[Obsidian]: https://obsidian.md
[project page]: https://github.com/users/gma/projects/1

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

We're using the following tools: [blue] (a code formatter); [mypy] (the type checker); and [pytest] (the test runner).

All three will be run in sequence by the build script:

```sh
./build
```

[blue]: https://pypi.org/project/blue/
[mypy]: https://mypy-lang.org/
[pytest]: https://pytest.org/
