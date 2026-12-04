from file_i_make import main


def run_story(monkeypatch, capsys, tmp_path, story, answers):
    (tmp_path / "game.txt").write_text(story, encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    responses = iter(answers)
    monkeypatch.setattr("builtins.input", lambda *args: next(responses))

    main()

    assert next(responses, None) is None, "Not all placeholders were prompted for"
    return capsys.readouterr().out


def test_all_placeholder_types(monkeypatch, capsys, tmp_path):
    output = run_story(
        monkeypatch, capsys, tmp_path,
        "The ADJECTIVE bird will VERB ADVERB near the NOUN.",
        ["bright", "dance", "quietly", "tree"],
    )
    assert "The bright bird will dance quietly near the tree." in output


def test_repeated_placeholders(monkeypatch, capsys, tmp_path):
    output = run_story(
        monkeypatch, capsys, tmp_path,
        "ADJECTIVE NOUN VERB ADVERB. ADJECTIVE NOUN VERB ADVERB.",
        ["small", "cat", "ran", "quickly", "tall", "dog", "slept", "peacefully"],
    )
    assert "small cat ran quickly. tall dog slept peacefully." in output


def test_story_order_and_formatting(monkeypatch, capsys, tmp_path):
    output = run_story(
        monkeypatch, capsys, tmp_path,
        "NOUN, ADJECTIVE NOUN!\nThen VERB; finally ADVERB.",
        ["Alice", "happy", "friend", "jumped", "softly"],
    )
    assert "Alice, happy friend!\nThen jumped; finally softly." in output


def test_no_placeholders(monkeypatch, capsys, tmp_path):
    output = run_story(
        monkeypatch, capsys, tmp_path,
        "Nothing needs replacing.\nThe story stays the same.",
        [],
    )
    assert "Nothing needs replacing.\nThe story stays the same." in output

