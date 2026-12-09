import tasktrack


def test_add_task(monkeypatch):
    tasks = []
    monkeypatch.setattr("builtins.input", lambda _: "Study Python")
    assert tasktrack.add_task(tasks) is True
    assert tasks == ["Study Python"]


def test_add_empty_task(monkeypatch):
    tasks = []
    monkeypatch.setattr("builtins.input", lambda _: "")
    assert tasktrack.add_task(tasks) is False
    assert tasks == []


def test_remove_task(monkeypatch):
    tasks = ["Study Python", "Review Git"]
    monkeypatch.setattr("builtins.input", lambda _: "1")
    assert tasktrack.remove_task(tasks) is True
    assert tasks == ["Review Git"]


def test_load_and_save_tasks(tmp_path):
    filename = tmp_path / "tasks.txt"
    tasks = ["Study Python", "Complete homework"]

    tasktrack.save_tasks(tasks, filename)
    loaded_tasks = tasktrack.load_tasks(filename)

    assert loaded_tasks == tasks

def test_view_tasks(capsys):
    tasks = ["Study Python"]

    tasktrack.view_tasks(tasks)

    captured = capsys.readouterr()
    assert "Study Python" in captured.out


def test_view_empty_tasks(capsys):
    tasktrack.view_tasks([])

    captured = capsys.readouterr()
    assert "No tasks found." in captured.out


def test_load_empty_file(tmp_path):
    filename = tmp_path / "empty.txt"
    filename.write_text("", encoding="utf-8")

    assert tasktrack.load_tasks(filename) == []


def test_remove_invalid_selection(monkeypatch):
    tasks = ["Study Python"]
    monkeypatch.setattr("builtins.input", lambda _: "abc")

    result = tasktrack.remove_task(tasks)

    assert result is False
    assert tasks == ["Study Python"]


def test_remove_out_of_range(monkeypatch):
    tasks = ["Study Python"]
    monkeypatch.setattr("builtins.input", lambda _: "5")

    result = tasktrack.remove_task(tasks)

    assert result is False
    assert tasks == ["Study Python"]



def test_display_menu(capsys):
    tasktrack.display_menu()

    captured = capsys.readouterr()

    assert "TaskTrack Menu" in captured.out
    assert "1. View Tasks" in captured.out
    assert "2. Add Task" in captured.out
    assert "3. Remove Task" in captured.out
    assert "4. Exit" in captured.out 

def test_main_exit(monkeypatch, tmp_path):
    monkeypatch.setattr(tasktrack, "TASKS_FILE", str(tmp_path / "tasks.txt"))
    inputs = iter(["4"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tasktrack.main()


def test_main_invalid_choice(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(tasktrack, "TASKS_FILE", str(tmp_path / "tasks.txt"))
    inputs = iter(["9", "4"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tasktrack.main()

    assert "Please enter 1, 2, 3, or 4." in capsys.readouterr().out


def test_main_add_task(monkeypatch, tmp_path):
    filename = tmp_path / "tasks.txt"
    monkeypatch.setattr(tasktrack, "TASKS_FILE", str(filename))
    inputs = iter(["2", "Finish homework", "4"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tasktrack.main()

    assert filename.read_text(encoding="utf-8") == "Finish homework\n"


def test_main_remove_task(monkeypatch, tmp_path):
    filename = tmp_path / "tasks.txt"
    filename.write_text("Finish homework\n", encoding="utf-8")
    monkeypatch.setattr(tasktrack, "TASKS_FILE", str(filename))
    inputs = iter(["3", "1", "4"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    tasktrack.main()

    assert filename.read_text(encoding="utf-8") == ""
