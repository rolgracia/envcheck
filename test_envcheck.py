import envcheck


def test_parse_env_handles_comments_quotes_export(tmp_path):
    p = tmp_path / ".env"
    p.write_text('# comment\nexport A=1\nB="two"\nC=\n\n', encoding="utf-8")
    data = envcheck.parse_env(str(p))
    assert data == {"A": "1", "B": "two", "C": ""}


def test_check_detects_missing_and_empty(capsys):
    example = {"A": "x", "B": "y", "C": "z"}
    env = {"A": "1", "C": ""}
    problems = envcheck.check(env, example, strict=False)
    assert problems is True
    out = capsys.readouterr().out
    assert "B" in out  # missing
    assert "C" in out  # empty


def test_check_ok(capsys):
    example = {"A": "x"}
    env = {"A": "1"}
    assert envcheck.check(env, example, strict=False) is False
    assert "OK" in capsys.readouterr().out


def test_strict_flags_extra():
    example = {"A": "x"}
    env = {"A": "1", "EXTRA": "2"}
    assert envcheck.check(env, example, strict=True) is True
    assert envcheck.check(env, example, strict=False) is False
