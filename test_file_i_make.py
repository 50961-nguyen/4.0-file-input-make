from file_i_make import main

class MockFile:
    def __init__(self):
        self.data = "ADJECTIVE NOUN VERB ADVERB"
    
    def read(self):
        return self.data

    def readline(self):
        assert False, "I would not use the readline() function if I were you"

    def readlines(self):
        return self.data

class MockReader:
    def __init__(self, file_name):
        assert file_name in ["game.txt"], "You must read from game.txt"

    def __enter__(self):
        return MockFile()

    def __exit__(self, *args, **kwargs):
        pass


def test_madlibs(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "~")
    monkeypatch.setattr("builtins.open", lambda file_name, *args, **kwargs: MockReader(file_name))
    main()
    captured = capsys.readouterr()
    
    assert captured.out.count("~") > 0
   
