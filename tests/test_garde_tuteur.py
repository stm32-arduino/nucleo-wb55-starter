"""Tests de la garde du tuteur IA et de la cohérence du dépôt nucleo-wb55-starter."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
GARDE = RACINE / ".agents" / "garde-tuteur.py"


def lancer_garde(payload: dict) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-I", str(GARDE)],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        check=False,
    )


class GardeTuteurTest(unittest.TestCase):
    def test_commandes_autorisees(self):
        for cmd in (
            "nucleo-exemples",
            "nucleo-exemples ble",
            "nucleo-compiler",
            "nucleo-compiler Base/Blink",
            "nucleo-televerser",
            "git status",
            "cat src/main.cpp",
        ):
            r = lancer_garde({"tool_name": "Bash", "tool_input": {"command": cmd}})
            self.assertEqual(r.returncode, 0, f"aurait dû passer : {cmd} ({r.stderr})")

    def test_commandes_refusees(self):
        for cmd in (
            "nucleo-sauver",
            "nucleo-copier Base/Blink",
            "rm src/main.cpp",
            "echo x > src/main.cpp",
            "git commit -m x",
            "python3 -c 'print(1)'",
        ):
            r = lancer_garde({"tool_name": "Bash", "tool_input": {"command": cmd}})
            self.assertEqual(r.returncode, 2, f"aurait dû être refusé : {cmd}")
            self.assertEqual(json.loads(r.stdout)["permissionDecision"], "deny")

    def test_outils_lecture_et_ecriture(self):
        self.assertEqual(lancer_garde({"tool_name": "Read", "tool_input": {}}).returncode, 0)
        self.assertEqual(lancer_garde({"tool_name": "Edit", "tool_input": {}}).returncode, 2)
        self.assertEqual(lancer_garde({"tool_name": "run_task", "tool_input": {}}).returncode, 2)

    def test_json_valides_et_completion_copilot_desactivee(self):
        for rel in (
            ".devcontainer/devcontainer.json",
            ".vscode/tasks.json",
            ".vscode/settings.json",
            ".github/hooks/garde-tuteur.json",
            ".claude/settings.json",
        ):
            json.loads((RACINE / rel).read_text(encoding="utf-8"))
        settings = json.loads((RACINE / ".vscode/settings.json").read_text(encoding="utf-8"))
        self.assertEqual(settings["github.copilot.enable"], {"*": False})

    def test_bloc_tutorat_synchronise(self):
        def extraire(p: Path) -> str:
            txt = p.read_text(encoding="utf-8")
            debut = txt.index("<!-- TUTEUR-PLAYBOOK-START -->")
            fin = txt.index("<!-- TUTEUR-PLAYBOOK-END -->")
            return txt[debut:fin]

        self.assertEqual(
            extraire(RACINE / "AGENTS.md"),
            extraire(RACINE / ".github/copilot-instructions.md"),
        )

    def test_lien_skills(self):
        lien = RACINE / ".claude" / "skills"
        self.assertTrue(lien.is_symlink())
        self.assertTrue((lien / "approfondir-une-notion" / "SKILL.md").is_file())
        self.assertTrue((lien / "quiz-thematique" / "SKILL.md").is_file())


if __name__ == "__main__":
    unittest.main()
