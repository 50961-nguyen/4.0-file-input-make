from file_i_make import main


def run_story(monkeypatch, capsys, tmp_path, story, answers):
    (tmp_path / "game.txt").write_text(story, encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    responses = iter(answers)
    monkeypatch.setattr("builtins.input", lambda *args: next(responses))

    main()

    assert next(responses, None) is None, "Not all placeholders were prompted for"
    return capsys.readouterr().out


def test_regular_placeholder_types(monkeypatch, capsys, tmp_path):
    output = run_story(
        monkeypatch, capsys, tmp_path,
        "The ADJECTIVE bird will VERB near the NOUN.",
        ["bright", "dance", "tree"],
    )
    assert "The bright bird will dance near the tree." in output


def test_regular_repeated_placeholders(monkeypatch, capsys, tmp_path):
    output = run_story(
        monkeypatch, capsys, tmp_path,
        "ADJECTIVE NOUN VERB. ADJECTIVE NOUN VERB.",
        ["small", "cat", "ran", "tall", "dog", "slept"],
    )
    assert "small cat ran. tall dog slept." in output


def test_regular_story_order_and_formatting(monkeypatch, capsys, tmp_path):
    output = run_story(
        monkeypatch, capsys, tmp_path,
        "NOUN, ADJECTIVE NOUN!\nThen VERB; finally NOUN.",
        ["Alice", "happy", "friend", "jumped", "Bob"],
    )
    assert "Alice, happy friend!\nThen jumped; finally Bob." in output


def test_no_placeholders(monkeypatch, capsys, tmp_path):
    output = run_story(
        monkeypatch, capsys, tmp_path,
        "Nothing needs replacing.\nThe story stays the same.",
        [],
    )
    assert "Nothing needs replacing.\nThe story stays the same." in output


# Extension tests (ADVERB) are not graded by the autograder.
def test_extension_adverb(monkeypatch, capsys, tmp_path):
    output = run_story(
        monkeypatch, capsys, tmp_path,
        "The bird flew ADVERB over the tree.",
        ["quickly"],
    )
    assert "The bird flew quickly over the tree." in output


def test_extension_adverb_and_verb(monkeypatch, capsys, tmp_path):
    output = run_story(
        monkeypatch, capsys, tmp_path,
        "The ADJECTIVE bird will VERB ADVERB near the NOUN.",
        ["bright", "dance", "quietly", "tree"],
    )
    assert "The bright bird will dance quietly near the tree." in output


def test_extension_repeated_with_adverb(monkeypatch, capsys, tmp_path):
    output = run_story(
        monkeypatch, capsys, tmp_path,
        "ADVERB VERB. ADVERB VERB.",
        ["quietly", "dance", "loudly", "sing"],
    )
    assert "quietly dance. loudly sing." in output

