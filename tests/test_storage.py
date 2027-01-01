from rednotebook import storage


def test_journal_size(tmp_path):
    data_dir = tmp_path / "journal [1]"
    assert storage.get_journal_size(str(data_dir)) == 0
    data_dir.mkdir()
    assert storage.get_journal_size(str(data_dir)) == 0
    (data_dir / "2026-01.txt").write_text("1: {text: foo}")
    (data_dir / "2026-02.txt").write_text("1: {text: bar}")
    (data_dir / "2026-02.old.txt").write_text("ignored")
    assert storage.get_journal_size(str(data_dir)) == 28
