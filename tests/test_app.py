from dm_assistant.app import main


def test_main(capsys):
    main()
    assert capsys.readouterr().out == "Hello from dm-assistant!\n"
