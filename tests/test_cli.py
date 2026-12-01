from gestion_notes.__main__ import main


def test_cli_etudiant_sans_note(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nGaston;\n", encoding="utf-8")

    main([str(fichier)])

    capture = capsys.readouterr()
    assert "Abena" in capture.out
    assert "Gaston" in capture.err
    assert "Avertissement" in capture.err
