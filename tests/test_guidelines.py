from pathlib import Path

from nexusspec import cli
from nexusspec.integrations.skills.providers.shared.prompt_loader import load_prompt_templates


def _guide_paths(project_dir: Path) -> list[Path]:
    return [project_dir / cli.DESIGN_GUIDES_DIR / name for name in cli.DESIGN_GUIDES]


def test_init_instala_rules_e_guias_de_design(runner, tmp_path, monkeypatch, no_editor):
    monkeypatch.setattr(cli, "_select_tool", lambda: None)

    result = runner.invoke(cli.main, ["init", "p", "--target", str(tmp_path)])

    assert result.exit_code == 0, result.output
    project_dir = tmp_path / "p"
    rules = (project_dir / cli.RULES_FILE).read_text(encoding="utf-8")
    assert "Definição de pronto" in rules
    assert "## Regras do projeto" in rules
    for guide in _guide_paths(project_dir):
        assert guide.read_text(encoding="utf-8").strip(), guide


def test_add_instala_rules_em_projeto_existente(runner, tmp_path, monkeypatch, no_editor):
    monkeypatch.setattr(cli, "_select_tool", lambda: None)
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(cli.main, ["add"])

    assert result.exit_code == 0, result.output
    assert (tmp_path / cli.RULES_FILE).exists()
    assert all(path.exists() for path in _guide_paths(tmp_path))


def test_init_nao_sobrescreve_rules_editado(runner, tmp_path, monkeypatch, no_editor):
    monkeypatch.setattr(cli, "_select_tool", lambda: None)
    rules = tmp_path / "p" / cli.RULES_FILE
    rules.parent.mkdir(parents=True)
    rules.write_text("# regras do time\n", encoding="utf-8")

    result = runner.invoke(cli.main, ["init", "p", "--target", str(tmp_path), "--force"])

    assert result.exit_code == 0, result.output
    assert rules.read_text(encoding="utf-8") == "# regras do time\n"


def test_update_atualiza_guias_e_preserva_rules(runner, project, no_editor):
    rules = project / cli.RULES_FILE
    rules.write_text("# regras do time\n", encoding="utf-8")
    guide = _guide_paths(project)[0]
    guide.write_text("versão antiga\n", encoding="utf-8")
    runner.invoke(cli.main, ["skills", "add", "--tool", "claude"])

    result = runner.invoke(cli.main, ["update"])

    assert result.exit_code == 0, result.output
    assert rules.read_text(encoding="utf-8") == "# regras do time\n"
    assert guide.read_text(encoding="utf-8") == cli._get_resource("design", guide.name)


def test_update_cria_rules_em_projeto_antigo(runner, project, no_editor):
    (project / cli.RULES_FILE).unlink()
    runner.invoke(cli.main, ["skills", "add", "--tool", "claude"])

    result = runner.invoke(cli.main, ["update"])

    assert result.exit_code == 0, result.output
    assert (project / cli.RULES_FILE).exists()


def test_recursos_nao_viram_skills(tmp_path):
    stems = {template.stem for template in load_prompt_templates(project_dir=tmp_path)}
    assert "rules" not in stems
    assert not stems & {Path(name).stem for name in cli.DESIGN_GUIDES}


def test_skills_referenciam_rules_e_guias():
    for skill in ("apply", "verify", "task", "specify"):
        content = cli._get_template(f"{skill}.md")
        assert "rules.md" in content, skill
    for skill in ("apply", "verify", "specify"):
        content = cli._get_template(f"{skill}.md")
        assert "ui-design-system.md" in content, skill
    for skill in ("apply", "verify"):
        content = cli._get_template(f"{skill}.md")
        assert "web-interface-guidelines.md" in content, skill
