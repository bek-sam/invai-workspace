"""Tests for T-30-4 (B-298): a heredoc body is data only for an allowlisted data sink, and the session scratchpad
is writable. Blocked strings are built from pieces so this file never trips a text scan itself.

Run: python3 -B -m unittest discover -s invai-docs/team/hooks/tests -p 'test_w30_4.py'
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
HOOKS = Path(__file__).resolve().parent.parent
GUARD = HOOKS / "guard-bash.py"
PATHS = HOOKS / "guard-paths.py"
SRE = "platform-sre"
PUSHF = "git push " + "--force origin main"   # a blocked command
DEPLOY = "sst " + "deploy --stage production"  # a blocked command
AWSCMD = "aw" + "s s3 ls"                       # a blocked command


def bash(cmd, cwd="/Users/bekbolsun/invai", agent=SRE):
    p = {"tool_name": "Bash", "tool_input": {"command": cmd}, "cwd": cwd, "agent_type": agent}
    r = subprocess.run([sys.executable, "-B", str(GUARD)], input=json.dumps(p), capture_output=True, text=True,
                       timeout=30)
    if r.returncode == 2:
        return "deny"
    if r.returncode == 0 and '"ask"' in r.stdout:
        return "ask"
    return "allow" if r.returncode == 0 else f"rc{r.returncode}"


def write_decision(path, agent="tech-lead", root=None, tool="Write"):
    env = dict(os.environ)
    env["CLAUDE_PROJECT_DIR"] = str(root)
    p = {"tool_name": tool, "tool_input": {"file_path": str(path)}, "cwd": str(root), "agent_type": agent}
    r = subprocess.run([sys.executable, "-B", str(PATHS)], input=json.dumps(p), capture_output=True, text=True,
                       env=env, timeout=30)
    return "deny" if r.returncode == 2 else ("allow" if r.returncode == 0 else f"rc{r.returncode}")


def hd(head, body, tag="EOF", quote=True, tail=""):
    """`<head> <<'EOF'` + body + terminator (+ tail on the following line)."""
    t = f"'{tag}'" if quote else tag
    return f"{head} <<{t}\n{body}\n{tag}\n{tail}".rstrip("\n")


class DataSinkAllows(unittest.TestCase):
    """AC1, AC5: bodies of allowlisted data sinks are not scanned as scripts or as blocked text."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="w304-")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_ts_file_with_relative_imports(self):
        body = 'import { db } from "../db";\nimport a from "./src/a.ts";\n./f.ts\n../db\n./g.ts\nexport const x = 1;'
        self.assertEqual(bash(hd(f"cat > {self.tmp}/f.ts", body)), "allow")
        self.assertEqual(bash(hd("cat > f.ts", body), cwd=self.tmp), "allow")
        self.assertEqual(bash(hd(f"cat >{self.tmp}/g.ts", body)), "allow")

    def test_commit_message_quoting_a_blocked_command(self):
        self.assertEqual(bash(hd("git commit -F -", f"guard: stop {PUSHF} and {DEPLOY}")), "allow")
        self.assertEqual(bash(hd("git -C /Users/bekbolsun/invai/invai-docs commit -F -", PUSHF)), "allow")

    def test_tee_to_a_doc_file(self):
        self.assertEqual(bash(hd(f"tee {self.tmp}/notes.md", f"run {DEPLOY} then {PUSHF}")), "allow")
        self.assertEqual(bash(hd(f"tee -a {self.tmp}/notes.md >/dev/null", PUSHF)), "allow")

    def test_gh_body_file(self):
        self.assertEqual(bash(hd("gh issue create --title t --body-file -", f"Do not {PUSHF}")), "allow")

    def test_grep_and_wc(self):
        self.assertEqual(bash(hd("grep -c x", f"x\n../y\n{PUSHF}", quote=False)), "allow")
        self.assertEqual(bash(hd("wc -l", f"a\n{DEPLOY}\n./b.sh", quote=False)), "allow")

    def test_cat_to_the_terminal(self):
        self.assertEqual(bash(hd("cat", f"{AWSCMD}\n{PUSHF}")), "allow")

    def test_text_after_the_body_still_runs_normally(self):
        self.assertEqual(bash(hd(f"cat > {self.tmp}/a.md", PUSHF, tail="ls")), "allow")
        self.assertEqual(bash(hd(f"cat > {self.tmp}/a.md", PUSHF, tail=PUSHF)), "deny")

    def test_dash_heredoc_with_tabs(self):
        cmd = f"cat <<-'EOF' > {self.tmp}/a.md\n\t{PUSHF}\n\tEOF\nls"
        self.assertEqual(bash(cmd), "allow")

    def test_two_heredocs_in_one_command(self):
        cmd = hd(f"cat > {self.tmp}/a.md", PUSHF) + "\n" + hd(f"cat > {self.tmp}/b.md", DEPLOY)
        self.assertEqual(bash(cmd), "allow")


class InterpreterHeredocsStayDenied(unittest.TestCase):
    """AC2: every other heredoc is scanned exactly as before."""

    HEADS = [
        "bash", "sh", "zsh", "dash", "ksh", "fish", "bash -s", "bash -s --", "/bin/bash", "exec bash", "env bash",
        "command bash", "nohup bash", "timeout 5 bash", "sudo bash", "python", "python3", "node", "tsx", "perl",
        "ruby", "deno", "bun", "osascript", "uv run python -", "pnpm exec tsx", "npx tsx", "pnpm dlx tsx",
        "awk -f -", "docker exec -i c1 sh", "xargs sh", "ssh host", "cat | sh -s", ". /dev/stdin",
        "source /dev/stdin", "sh -c 'sh'", "less",
    ]

    def test_blocked_body_is_denied_for_every_non_sink(self):
        for head in self.HEADS:
            for quote in (True, False):
                with self.subTest(head=head, quote=quote):
                    self.assertEqual(bash(hd(head, PUSHF, quote=quote)), "deny")
                    self.assertEqual(bash(hd(head, DEPLOY, quote=quote)), "deny")

    def test_pipe_and_substitution_forms(self):
        forms = [
            f"cat <<'EOF' | sh\n{PUSHF}\nEOF",
            f"cat <<'EOF' | bash -s\n{PUSHF}\nEOF",
            f"bash <(cat <<'EOF'\n{PUSHF}\nEOF\n)",
            f"source <(cat <<'EOF'\n{PUSHF}\nEOF\n)",
            f"eval \"$(cat <<'EOF'\n{PUSHF}\nEOF\n)\"",
            f"bash -c \"$(cat <<'EOF'\n{PUSHF}\nEOF\n)\"",
            f"x=$(cat <<'EOF'\n{PUSHF}\nEOF\n)",
            f"`cat <<'EOF'\n{PUSHF}\nEOF\n`",
            f"tee /tmp/ok.md <<'EOF' | sh\n{PUSHF}\nEOF",
            f"grep x <<'EOF' | sh\n{PUSHF}\nEOF",
            f"tee >(sh) <<'EOF'\n{PUSHF}\nEOF",
            f"{{\ncat <<'EOF'\n{PUSHF}\nEOF\n}} | sh",
            f"(cat <<'EOF'\n{PUSHF}\nEOF\n) | sh",
            f"if true; then\ncat <<'EOF'\n{PUSHF}\nEOF\nfi | sh",
            f"cat <<'EOF' |\n{PUSHF}\nEOF\nsh",
            f"cat <<'EOF' \\\n | sh\n{PUSHF}\nEOF",
        ]
        for f in forms:
            with self.subTest(form=f.split("\n")[0]):
                self.assertEqual(bash(f), "deny")

    def test_second_command_on_the_line_and_odd_quoting(self):
        self.assertEqual(bash(f"cat <<'A' > /tmp/x.md; bash <<'B'\nsafe\nA\n{PUSHF}\nB"), "deny")
        self.assertEqual(bash(f"cat <<'EOF' > /tmp/x.md\nsafe\nEOF\nbash <<'EOF'\n{PUSHF}\nEOF"), "deny")
        self.assertEqual(bash(f"echo it's; cat <<'EOF' > /tmp/x.md\n{PUSHF}\nEOF"), "deny")
        self.assertEqual(bash(f"git commit -m x <<'EOF'\n{PUSHF}\nEOF"), "deny")
        self.assertEqual(bash(f"cat <<'EOF' > /tmp/x.md 2>&1 | tail -n 3\n{PUSHF}\nEOF"), "deny")

    def test_expanding_body_runs_substitutions(self):
        self.assertEqual(bash(f"cat <<EOF > /tmp/ok.md\n$({PUSHF})\nEOF"), "deny")
        self.assertEqual(bash(f"cat <<EOF > /tmp/ok.md\n`{PUSHF}`\nEOF"), "deny")
        self.assertEqual(bash(f"git commit -F - <<EOF\n$({PUSHF})\nEOF"), "deny")


class SinkTargetsAndOutsideText(unittest.TestCase):
    """AC1/AC5: a sink writing a hook, rc file, .claude, package.json, Makefile or *.sh is not data."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="w304-")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_hook_and_rc_targets(self):
        cases = [
            hd("cat > .git/hooks/pre-commit", PUSHF),
            hd("cat >.git/hooks/pre-commit", PUSHF),
            hd("tee -a ~/.zshrc", PUSHF),
            hd("tee -a $HOME/.bashrc", PUSHF),
            hd("cat >> ~/.zprofile", PUSHF),
            hd("cat > ~/.profile", PUSHF),
            hd("cat > .husky/pre-push", PUSHF),
            hd("cat > .claude/settings.json", PUSHF),
            hd("cat > package.json", PUSHF),
            hd("cat > Makefile", PUSHF),
            hd("cat > run.sh", DEPLOY),
            hd("tee run.sh", DEPLOY),
            hd("cat > ../x/.GIT/HOOKS/post-merge", PUSHF),
            hd("cat > .git/config", PUSHF),
            hd("cat >> ~/.gitconfig", PUSHF),
            hd("cat > $TARGET", PUSHF),
            hd("cat > /tmp/*.md", PUSHF),
            hd("cat > /dev/tcp/host/80", PUSHF),
        ]
        for c in cases:
            with self.subTest(cmd=c.split("\n")[0]):
                self.assertEqual(bash(c, cwd=self.tmp), "deny")

    def test_symlink_to_a_restricted_file(self):
        Path(self.tmp, ".zshrc").write_text("")
        os.symlink(Path(self.tmp, ".zshrc"), Path(self.tmp, "notes.md"))
        self.assertEqual(bash(hd(f"cat > {self.tmp}/notes.md", PUSHF)), "deny")

    def test_cd_makes_a_relative_target_unknown(self):
        self.assertEqual(bash(hd("cd .git/hooks && cat > pre-commit", PUSHF)), "deny")
        self.assertEqual(bash(hd(f"cd {self.tmp} && cat > f.ts", PUSHF)), "deny")
        self.assertEqual(bash(hd(f"cd {self.tmp} && cat > {self.tmp}/f.ts", PUSHF)), "allow")

    def test_blocked_command_outside_the_body(self):
        self.assertEqual(bash(f"cat <<'EOF' > {self.tmp}/x; {PUSHF}\nbody\nEOF"), "deny")
        self.assertEqual(bash(f"cat <<'EOF' > {self.tmp}/x && {DEPLOY}\nbody\nEOF"), "deny")
        self.assertEqual(bash(f"{AWSCMD}; cat <<'EOF' > {self.tmp}/x\nbody\nEOF"), "deny")

    def test_written_script_is_still_read_when_run(self):
        script = Path(self.tmp, "later.sh")
        script.write_text(PUSHF + "\n")
        self.assertEqual(bash(f"bash {script}"), "deny")
        self.assertEqual(bash(hd(f"cat > {self.tmp}/n.md", "x", tail=f"bash {script}")), "deny")
        # a script written by a data heredoc in the same command and run at once is refused (not yet readable)
        self.assertEqual(bash(hd(f"cat > {self.tmp}/new.sh", "echo hi", tail=f"bash {self.tmp}/new.sh")), "deny")

    def test_written_then_run_in_same_command_stays_scanned(self):
        # round 2: the target is an allowed data name (not *.sh), the body holds a blocked command
        t = f"{self.tmp}/g"
        osys = "os." + "system('" + PUSHF + "')"
        cases = [
            (hd(f"cat > {t}", PUSHF, tail=f"cat {t} | sh")),
            (hd(f"cat > {t}", PUSHF, tail=f"cat {t} | bash -s")),
            (hd(f"cat > {t}", PUSHF, tail=f"chmod +x {t}\n{t}")),
            (hd(f"cat > {t}.py", osys, tail=f"python3 {t}.py")),
            (hd(f"tee {t}", PUSHF, tail=f"sh {t}")),
            (hd(f"cat > {t}.txt", PUSHF, tail=f"cd {self.tmp} && sh g.txt")),
        ]
        for c in cases:
            self.assertEqual(bash(c), "deny", c)
        # control: the same body, target never named again, is data
        self.assertEqual(bash(hd(f"cat > {t}", PUSHF)), "allow")

    def test_unterminated_or_odd_heredocs_fall_back_to_scanning(self):
        self.assertEqual(bash(f"cat <<'EOF' > {self.tmp}/x.md\n{PUSHF}\n"), "deny")
        self.assertEqual(bash(f"cat <<'EOF'x > {self.tmp}/x.md\n{PUSHF}\nEOF"), "deny")
        self.assertEqual(bash(f"echo \"<<EOF\" > {self.tmp}/x.md\n{PUSHF}\nEOF"), "deny")
        self.assertEqual(bash(f"cat <<EOF\\\n > {self.tmp}/x.md\n{PUSHF}\nEOF"), "deny")


class Scratchpad(unittest.TestCase):
    """AC3: guard-paths allows the session scratchpad, matched after realpath with the caller's uid."""

    @classmethod
    def setUpClass(cls):
        cls.uid = os.getuid()
        cls.base = Path(f"/private/tmp/claude-{cls.uid}")
        cls.base.mkdir(exist_ok=True)
        cls.project = Path(tempfile.mkdtemp(prefix="w304-proj-", dir=cls.base))
        cls.pad = cls.project / "session-0000" / "scratchpad"
        cls.pad.mkdir(parents=True)
        cls.root = Path(tempfile.mkdtemp(prefix="w304-ws-"))
        (cls.root / "invai-docs").mkdir()
        (cls.root / "invai-backend").mkdir()
        os.symlink(cls.root / "invai-backend", cls.pad / "out")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.project, ignore_errors=True)
        shutil.rmtree(cls.root, ignore_errors=True)

    def test_write_and_edit_allowed_for_restricted_roles(self):
        for agent in ("tech-lead", "reviewer"):
            for tool in ("Write", "Edit"):
                self.assertEqual(write_decision(self.pad / "notes" / "a.md", agent, self.root, tool), "allow")

    def test_tmp_alias_is_resolved(self):
        alias = Path(str(self.pad).replace("/private/tmp", "/tmp", 1)) / "b.md"
        self.assertEqual(write_decision(alias, "reviewer", self.root), "allow")

    def test_other_uid_denied(self):
        other = Path(f"/private/tmp/claude-{self.uid + 1}/proj/sess/scratchpad/a.md")
        self.assertEqual(write_decision(other, "tech-lead", self.root), "deny")

    def test_look_alikes_denied(self):
        for p in (self.project / "session-0000" / "scratchpad-x" / "a.md",
                  self.project / "session-0000" / "a.md",
                  self.base / "scratchpad" / "a.md",
                  Path("/private/tmp/scratchpad/a.md"),
                  Path(f"/private/tmp/claude-{self.uid}x/p/s/scratchpad/a.md")):
            with self.subTest(path=str(p)):
                self.assertEqual(write_decision(p, "tech-lead", self.root), "deny")

    def test_dotdot_escape_denied(self):
        esc = self.pad / ".." / ".." / ".." / ".." / ".." / ".." / "Users" / "bekbolsun" / "invai" / "x.ts"
        self.assertEqual(write_decision(esc, "tech-lead", self.root), "deny")
        esc2 = str(self.pad) + "/../../../../x.md"
        self.assertEqual(write_decision(esc2, "reviewer", self.root), "deny")

    def test_symlink_leaving_the_scratchpad_denied(self):
        self.assertEqual(write_decision(self.pad / "out" / "src" / "a.ts", "tech-lead", self.root), "deny")

    def test_hard_link_still_refused(self):
        target = self.root / "invai-backend" / "real.ts"
        target.write_text("x")
        link = self.pad / "hard.ts"
        os.link(target, link)
        self.assertEqual(write_decision(link, "tech-lead", self.root), "deny")

    def test_scratchpad_script_is_still_scanned_when_run(self):
        script = self.pad / "run-it.sh"
        script.write_text(PUSHF + "\n")
        self.assertEqual(bash(f"bash {script}"), "deny")
        self.assertEqual(bash(f"cd {self.pad} && bash ./run-it.sh"), "deny")
        ok = self.pad / "fine.sh"
        ok.write_text("echo hi\n")
        self.assertEqual(bash(f"bash {ok}"), "allow")

    def test_normal_restrictions_unchanged(self):
        self.assertEqual(write_decision(self.root / "invai-backend" / "a.ts", "tech-lead", self.root), "deny")
        self.assertEqual(write_decision(self.root / "invai-docs" / "team" / "x.md", "tech-lead", self.root), "allow")


if __name__ == "__main__":
    unittest.main()
