import os

from rednotebook.util import filesystem
from rednotebook.util.filesystem import get_journal_title


def test_journal_title():
    root = os.path.abspath(os.sep)
    dirs = [
        ("/home/my journal", "my journal"),
        ("/my journal/", "my journal"),
        ("/home/name/Journal", "Journal"),
        ("/home/name/jörnal", "jörnal"),
        (root, root),
    ]
    for path, title in dirs:
        assert get_journal_title(path) == title


def test_nvidia_detection(monkeypatch, tmp_path):
    vendor_files = [tmp_path / "intel", tmp_path / "other"]
    monkeypatch.setattr(filesystem.os.path, "exists", lambda path: False)
    monkeypatch.setattr(filesystem.glob, "glob", lambda pattern: vendor_files)
    vendor_files[0].write_text("0x8086\n")
    # The second file is missing, which must not lead to an error.
    assert not filesystem._is_nvidia_graphics_detected()
    vendor_files[1].write_text("0x10de\n")
    assert filesystem._is_nvidia_graphics_detected()
