"""Create immutable new research files via same-directory atomic publication.

Supported local filesystems must provide atomic no-replace rename (Windows)
or hard links (POSIX). No unsafe overwrite/copy fallback is attempted.
"""
import os
from pathlib import Path
import tempfile


def _publish(temp, destination):
    if os.name == "nt":
        # Unlike POSIX rename, Windows os.rename refuses an existing target.
        os.rename(temp, destination)
    else:
        # Link is atomic and refuses an existing target, including a symlink.
        os.link(temp, destination)


def _sync_parent(parent):
    if os.name == "nt":
        return  # Python does not expose portable directory fsync on Windows.
    fd = os.open(parent, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def write_new_text(path, data):
    """Publish a complete UTF-8 file or fail without overwriting existing data.

    Serialize before entry. Flush/fsync the file before publishing. A killed
    process may leave a private .dlr-pending-* temporary file; never treat it
    as a valid record or automatically delete other processes' temporary files.
    Directory durability is best-effort on Windows; a failure after publishing
    may leave the complete target present. This is not backup or power-loss
    protection for every filesystem/storage device.
    """
    if type(data) is not str:
        raise TypeError("Expected serialized text")
    destination = Path(path)
    parent = destination.parent.resolve(strict=True)
    destination = parent / destination.name
    if os.path.lexists(destination):
        raise FileExistsError(str(destination))
    payload = data.encode("utf-8")
    fd, name = tempfile.mkstemp(prefix=".dlr-pending-", suffix=".tmp", dir=parent)
    temp = Path(name)
    published = False
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        _publish(temp, destination)
        published = True
    finally:
        # Only clean the temporary path that this invocation created.
        # Never unlink destination, even if synchronization fails.
        temp.unlink(missing_ok=True)
    if published:
        try:
            _sync_parent(parent)
        except OSError as exc:
            raise OSError("Complete target published; directory sync failed: "
                          + str(destination)) from exc
