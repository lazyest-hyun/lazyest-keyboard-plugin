"""Run from the repository root with python3 -I .github/check_public.py."""
import json
import os
import posixpath
import re
import subprocess

from pathlib import Path
from urllib.parse import unquote, urlsplit

FILES = {
    "README.md", ".github/SECURITY.md", ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/ISSUE_TEMPLATE/bug.yml", ".github/ISSUE_TEMPLATE/idea.yml",
    ".github/ISSUE_TEMPLATE/config.yml", ".github/workflows/public-files.yml",
    ".github/check_public.py",
    "keyboard-plugin.json",
}
PRIVATE = re.compile(
    r"/(?:Users|home)/[^\s/]+/|file:[/]{2}|-----BEGIN [\w ]*PRIVATE KEY-----"
    r"|(?:gh[pousr]_|github_pat_|sk-)[\w-]{20,}|Bearer\s+[\w.-]{16,}"
    r"|(?<![\w.+-])[\w.+-]{1,64}@(?!users\.noreply\.github\.com\b)[\w.-]+\.[a-z]{2,}\b", re.I)
PAGES = re.compile(r"/lazyest-hyun/lazyest-(?:apps-releases|keyboard-plugin|going-out|convenience)"
                   r"(?:/(?:security/advisories/new|issues(?:/new(?:/choose)?)?|releases"
                   r"(?:/(?:latest|tag/[\w.-]+|download/[\w.-]+/[\w.-]+))?))?/?")

def check(ok, message):
    if not ok:
        raise SystemExit(message)

def allowed(name):
    return name in FILES

def privacy(data):
    check(not PRIVATE.search(data) and "\0" not in data, "Possible private data. Review files and commit messages.")

def git(*args):
    return subprocess.check_output(["git", *args])

def history(base):
    # Also check files added and removed again within the same PR or push.
    check(re.fullmatch("[0-9a-f]{40}", base), "Unexpected base revision")
    span = "HEAD" if base == "0"*40 else base + "..HEAD"
    privacy(git("log", "--format=%B", span).decode())
    seen = set()
    for rev in git("rev-list", span).decode().splitlines():
        for entry in git("ls-tree", "-rz", rev).split(b"\0")[:-1]:
            header, raw = entry.split(b"\t", 1)
            mode, _, oid = header.split()
            name = raw.decode()
            check(mode == b"100644" and allowed(name), "Non-public file or mode in " + rev[:10])
            if (oid, name) not in seen:
                seen.add((oid, name))
                validate(name, git("cat-file", "blob", oid.decode()))

def unique(items):
    result = dict(items)
    check(len(result) == len(items), "Duplicate JSON key")
    return result

def parse(data):
    return json.loads(data, object_pairs_hook=unique, parse_constant=lambda _: check(False, "Invalid JSON number"))

def validate(name, data):
    check(len(data) <= 1 << 20, "File too large: " + name)

    text = data.decode("utf-8")
    privacy(text)
    if name.endswith(".json"):
        return parse(text)
    return text

def links(name, text):
    # Validate local links without making any external request.
    refs = re.findall(r"(!?)\[[^\]]*\]\(([^)]*)\)", text)
    refs += [("", url) for url in re.findall(r"^\s+url: (\S+)$", text, re.M)]
    for image, href in refs:
        check(href, "Empty link in " + name)
        url = urlsplit(href)
        if url.scheme or url.netloc:
            check(not image and url.scheme == "https" and url.netloc == "github.com"
                  and not url.query and PAGES.fullmatch(url.path), "Check public GitHub URL in " + name)
            continue
        path = Path(posixpath.normpath(Path(name).parent / unquote(url.path))) if url.path else Path(name)
        check(str(path) in files and (not image or path.suffix == ".png"), "Broken local link in " + name)
        if url.fragment:
            check(path.suffix == ".md", "Expected a Markdown anchor in " + name)
            headings = re.findall(r"^#+ (.+)$", files[str(path)], re.M)
            check(unquote(url.fragment) in [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings],
                  "Unknown heading in " + name)


base = os.getenv("BASE_SHA")
if base:
    history(base)
files = {}
for path in Path(".").rglob("*"):
    if path.parts[0] == ".git":
        continue
    check(not path.is_symlink(), "Symlinks are not public files")
    if path.is_dir():
        continue
    name = str(path)
    check(allowed(name) and path.is_file() and not path.stat().st_mode & 0o111, "Unexpected file or mode")
    files[name] = validate(name, path.read_bytes())
check(FILES <= files.keys(), "Missing public files: " + ", ".join(sorted(FILES - files.keys())))
for name, data in files.items():
    if name.endswith((".md", ".yml")):
        links(name, data)
info = files["keyboard-plugin.json"]
check(info["schemaVersion"] == 1 and info["id"] == "lazyest-keyboard"
      and info["feature"] == "input.native-switch" and info["architecture"] == "arm64"
      and re.fullmatch(r"\d+\.\d+\.\d+", info["version"]) and info["build"] > 0 and info["revision"] > 0
      and info["bytes"] > 0 and re.fullmatch("[0-9a-f]{64}", info["sha256"]), "Invalid keyboard metadata")
release = f"{info['version']}-build{info['build']}"
asset = f"Lazyest-Keyboard-Setup-{release}-r{info['revision']}-arm64.zip"
check(info["asset"] == asset and f"/releases/download/v{release}/{asset}" in files["README.md"],
      "Update the keyboard download link and manifest together")

print("Verified", len(files), "public files")
