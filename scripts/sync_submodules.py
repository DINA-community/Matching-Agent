
"""Synchronize development submodules with configured upstream release tags.

Release signatures are checked for presence, not cryptographic validity.

Usage:
    python3 scripts/sync_submodules.py
    python3 scripts/sync_submodules.py --stage

Created with LLM assistance.
"""

import argparse
import logging
import re
import subprocess
import tomllib
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "pyproject.toml"
DEV_ROOT = ROOT / "dev"

GIT_TIMEOUT = 120
REMOTE = "origin"

TAG_PATTERN = re.compile(r"[A-Za-z0-9][A-Za-z0-9._/-]*")

SIGNATURE_MARKERS = (
    "-----BEGIN PGP SIGNATURE-----",
    "-----BEGIN SSH SIGNATURE-----",
    "-----BEGIN SIGNED MESSAGE-----",
)

logger = logging.getLogger(__name__)


@dataclass(frozen=True, slots=True)
class SubmoduleRelease:
    """Configured development submodule release."""

    path: str
    tag: str

    @property
    def directory(self) -> Path:
        """Return the absolute submodule directory."""
        return ROOT / self.path

    @property
    def tag_ref(self) -> str:
        """Return the fully qualified Git tag reference."""
        return f"refs/tags/{self.tag}"


def git(*args: str, cwd: Path = ROOT) -> str:
    """Execute a Git command and return its standard output."""
    result = subprocess.run(
        ["git", "--no-replace-objects", "--literal-pathspecs", *args],
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
        timeout=GIT_TIMEOUT,
    )
    return result.stdout.strip()


def validate_path(path: str) -> None:
    """Ensure the submodule path is located below dev/."""
    relative = Path(path)
    directory = (ROOT / relative).resolve()

    if (
        relative.is_absolute()
        or ".." in relative.parts
        or relative.as_posix() != path
        or not relative.is_relative_to("dev")
        or relative == Path("dev")
        or not directory.is_relative_to(DEV_ROOT.resolve())
        or not directory.is_relative_to(ROOT)
        or directory == DEV_ROOT.resolve()
    ):
        raise ValueError(f"Invalid submodule path: {path}")


def validate_tag(tag: object) -> str:
    """Validate and return a Git release tag."""
    if not isinstance(tag, str) or not TAG_PATTERN.fullmatch(tag):
        raise ValueError(f"Invalid release tag: {tag!r}")

    git("check-ref-format", f"refs/tags/{tag}")

    return tag


def load_config() -> list[SubmoduleRelease]:
    """Load configured development submodule releases."""
    with CONFIG.open("rb") as file:
        config = tomllib.load(file)

    modules = config["tool"]["matcher"]["dev"]["submodules"]

    if not isinstance(modules, dict) or not modules:
        raise ValueError("No development submodules configured.")

    releases: list[SubmoduleRelease] = []

    for path, settings in modules.items():
        validate_path(path)

        if not isinstance(settings, dict):
            raise ValueError(f"Invalid configuration: {path}")

        tag = validate_tag(settings.get("tag"))
        releases.append(SubmoduleRelease(path=path, tag=tag))

    return releases


def validate_submodule(release: SubmoduleRelease) -> None:
    """Ensure the path is registered as an unconflicted Git submodule."""
    entry = git("ls-files", "--stage", "--", release.path)

    # Git index format:
    # <mode> <object-id> <stage>\t<path>
    metadata, separator, path = entry.partition("\t")
    fields = metadata.split()

    if (
        len(entry.splitlines()) != 1
        or not separator
        or len(fields) != 3
        or fields[0] != "160000"
        or fields[2] != "0"
        or path != release.path
    ):
        raise ValueError(f"Not a registered submodule: {release.path}")


def ensure_clean(release: SubmoduleRelease) -> None:
    """Reject submodules containing local modifications."""
    status = git(
        "status",
        "--porcelain",
        "--untracked-files=all",
        "--ignore-submodules=none",
        cwd=release.directory,
    )

    if status:
        raise RuntimeError(
            f"Submodule contains local changes: {release.path}\n{status}"
        )


def initialize_submodule(release: SubmoduleRelease) -> None:
    """Initialize a missing submodule without resetting existing checkouts."""
    if not (release.directory / ".git").exists():
        logger.info("Initializing %s", release.path)

        git(
            "submodule",
            "update",
            "--init",
            "--checkout",
            "--",
            release.path,
        )

    ensure_clean(release)


def fetch_release(release: SubmoduleRelease) -> None:
    """Fetch the configured release tag without forcing updates."""
    logger.info("Fetching %s: %s", release.path, release.tag)

    git(
        "fetch",
        "--no-tags",
        REMOTE,
        f"{release.tag_ref}:{release.tag_ref}",
        cwd=release.directory,
    )


def has_signature(object_id: str, directory: Path) -> bool:
    """Check whether a Git tag or commit contains signature markers."""
    object_type = git("cat-file", "-t", object_id, cwd=directory)
    content = git("cat-file", object_type, object_id, cwd=directory)

    match object_type:
        case "tag":
            return any(
                line in SIGNATURE_MARKERS
                for line in content.splitlines()
            )

        case "commit":
            headers = content.partition("\n\n")[0]

            return any(
                line.startswith(("gpgsig ", "gpgsig-sha256 "))
                for line in headers.splitlines()
            )

        case _:
            raise RuntimeError(
                f"Unsupported Git object type: {object_type}"
            )


def check_release_signature(release: SubmoduleRelease) -> str:
    """Require signature presence and return the release commit SHA."""
    directory = release.directory

    tag_oid = git(
        "rev-parse",
        "--verify",
        release.tag_ref,
        cwd=directory,
    )

    if not has_signature(tag_oid, directory):
        raise RuntimeError(
            f"No signature found: {release.path} ({release.tag})"
        )

    commit = git(
        "rev-parse",
        "--verify",
        f"{tag_oid}^{{commit}}",
        cwd=directory,
    )

    logger.info(
        "Signature present (not verified): %s (%s)",
        release.path,
        release.tag,
    )

    return commit


def checkout_release(release: SubmoduleRelease, commit: str) -> None:
    """Check out the selected release commit in detached HEAD mode."""
    ensure_clean(release)

    git("checkout", "--detach", commit, cwd=release.directory)

    git(
        "submodule",
        "update",
        "--init",
        "--recursive",
        "--checkout",
        cwd=release.directory,
    )

    actual_commit = git("rev-parse", "HEAD", cwd=release.directory)

    if actual_commit != commit:
        raise RuntimeError(
            f"Unexpected commit for {release.path}: "
            f"expected {commit}, got {actual_commit}"
        )

    ensure_clean(release)

    logger.info(
        "Synchronized %s: %s (%s)",
        release.path,
        release.tag,
        commit,
    )


def sync_submodules(*, stage: bool = False) -> None:
    """Synchronize configured development submodule releases."""
    releases = load_config()

    # Validate all configured paths before modifying submodules.
    for release in releases:
        validate_submodule(release)

    for release in releases:
        initialize_submodule(release)

    # Resolve all releases before performing release checkouts.
    signed_releases: dict[SubmoduleRelease, str] = {}

    for release in releases:
        fetch_release(release)
        signed_releases[release] = check_release_signature(release)

    # Check out the selected release commits.
    for release, commit in signed_releases.items():
        checkout_release(release, commit)

    # Stage gitlinks only after successful synchronization.
    if stage:
        git("add", "--", *(release.path for release in signed_releases))
        logger.info("Submodule references staged successfully.")

    logger.info(
        "Successfully synchronized %d development submodules.",
        len(signed_releases),
    )


def main() -> int:
    """Run the development submodule synchronizer."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--stage",
        action="store_true",
        help="Stage synchronized submodule references.",
    )
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s",
    )

    try:
        sync_submodules(stage=args.stage)

    except subprocess.CalledProcessError as exc:
        logger.error(
            "Git command failed (exit code %d): %s\n%s",
            exc.returncode,
            exc.cmd,
            (exc.stderr or "").strip(),
        )
        return 1

    except subprocess.TimeoutExpired as exc:
        logger.error(
            "Git command exceeded timeout of %s seconds: %s",
            exc.timeout,
            exc.cmd,
        )
        return 1

    except (OSError, ValueError, KeyError, TypeError, RuntimeError) as exc:
        logger.error("%s", exc)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
