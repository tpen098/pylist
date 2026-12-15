# Pylist

Learn Python by building a music player, one feature at a time. Start with a
dictionary that describes one song. Over [56 milestones](TODO.md), turn that
song into a collection, build playlists, and eventually play real audio.

## Run Pylist

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run
these commands from the repository root.

```sh
uv sync --locked
uv run pylist
```

The first command creates a local virtual environment in `.venv` and installs
the versions recorded in `uv.lock`. The project uses Python 3.12 by default.
You can run commands with `uv run` without activating the environment.

The starter program prints `Hello from pylist!`. No music files or API keys
are needed to begin.

## Build your first feature

Open [Milestone 01](TODO.md#01-my-first-song-variables-and-dictionaries) and
edit `main()` in [src/pylist/__init__.py](src/pylist/__init__.py). Replace the
greeting with the title, artist, and duration of a song you like. Run
`uv run pylist` again to see your changes.

Check off each task in [TODO.md](TODO.md) as you finish it. Later milestones
revisit earlier code. For example, in Milestone 03 you'll replace the song
dictionaries with instances of a `Song` class.

## Check your code

Ruff is included as a development dependency. It checks for common Python
errors, sorts imports, and formats code.

| Command | What it does |
| --- | --- |
| `uv run ruff check` | Report lint issues and unsorted imports |
| `uv run ruff check --fix` | Apply available safe fixes |
| `uv run ruff format` | Format Python files |
| `uv run ruff format --check` | Check formatting without editing files |
| `uv run mypy src tests` | Check Python types |
| `uv run pytest` | Run the tests |
| `uv build` | Build the source distribution and wheel |

### Submit a change

Choose an issue on the [project board](https://github.com/users/tpen098/projects/1/views/2)
and create a branch from `master`. Open a pull request against `master` and
include `Closes #1` in the description, replacing 1 with your issue number.
GitHub runs the checks above and requests review from @tpen098.

### VS Code

Open the repository folder and install the recommended Python and Ruff
extensions. The workspace uses `.venv`, formats Python files on save, and
sorts imports on explicit saves. If VS Code already has a different interpreter
selected, run **Python: Select Interpreter** and choose the one in `.venv`.

## License

[MIT](LICENSE.md)
