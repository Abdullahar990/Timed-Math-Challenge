import main


def test_answers_match_the_question():
    for _ in range(500):
        expr, answer = main.generate_problems()
        left, operator, right = expr.split()
        assert main.MIN_OPERAND <= int(left) <= main.MAX_OPERAND
        assert main.MIN_OPERAND <= int(right) <= main.MAX_OPERAND
        assert answer == {"+": int(left) + int(right), "-": int(left) - int(right), "*": int(left) * int(right)}[operator]


def test_counts_wrong_answers_but_not_invalid_input(monkeypatch, capsys):
    monkeypatch.setattr(main, "generate_problems", lambda: ("3 + 4", 7))
    replies = iter(["", "abc", "8", "7"] + ["7"] * (main.TOTAL_PROBLEMS - 1))
    monkeypatch.setattr("builtins.input", lambda prompt: next(replies))
    main.main()
    out = capsys.readouterr().out
    assert "Number of incorrect attempts: 1" in out
    assert out.count("Please enter a valid integer.") == 1
