#!/usr/bin/env python3
"""Find a publisher skill for a client without its native plugin."""

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def locate(name, providers, home):
    for repo, provider in providers.items():
        if name not in provider["skills"]:
            continue
        relative = Path(provider["skills"][name])
        for location in provider["roots"]:
            root = home / location
            path = root / relative
            if (path.is_file() and path.resolve().is_relative_to(root.resolve())
                    and root.resolve().is_relative_to(home.resolve())):
                return path
        raise FileNotFoundError(f"Missing local plugin for {name}. See https://github.com/{repo}")
    raise ValueError(f"No managed plugin skill named {name}")


def link(source, directory, home):
    # Never replace a project override, a dangling link or a client-owned file.
    if (directory.name != "skills" or directory.is_symlink() or not directory.is_dir()
            or directory.resolve() != directory or not directory.is_relative_to(home)
            or directory.is_relative_to(ROOT) or directory == home / ".agents/skills"):
        raise ValueError("Choose an existing, non-shared client skills directory under HOME")
    target = directory / source.parent.name
    if target.is_symlink() and target.resolve() == source.parent.resolve():
        return target
    target.symlink_to(source.parent, target_is_directory=True)
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", nargs="+", help="Explicit skill names")
    parser.add_argument("--link-to", type=Path, help="Opt in to per-skill links for one client")
    args = parser.parse_args()
    home = Path.home().resolve()
    providers = json.loads((ROOT / "third-party-skills.json").read_text())["pluginSources"]
    try:
        for name in args.name:
            source = locate(name, providers, home)
            if args.link_to:
                print(link(source, args.link_to.expanduser().absolute(), home))
            else:
                print(source)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
