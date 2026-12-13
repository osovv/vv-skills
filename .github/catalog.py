"""Static checks for this repository's Markdown conventions, plus advisory PR metrics."""

import json
import re
from urllib.parse import unquote, urlsplit

import yaml


def prose(text):
    """Leave fenced examples out of link, heading and sibling checks."""
    fence = None
    for line in text.splitlines():
        if fence:
            if re.fullmatch(fence[0] + "{" + str(len(fence)) + ",}", line.strip()):
                fence = None
        elif match := re.match(r"^ {0,3}(`{3,}|~{3,})", line):
            fence = match[1]
        else:
            yield line


def anchors(text):
    seen = set()
    for line in prose(text):
        if not re.match(r"^#{1,6} ", line):
            continue
        heading = re.sub(r"\[([^]]*)\]\([^)]+\)", r"\1", line)
        slug = re.sub(r"[^\w -]", "", heading.lstrip("# ").strip().lower()).replace(" ", "-")
        key, i = slug, 0
        while key in seen:
            i += 1
            key = f"{slug}-{i}"
        seen.add(key)
    return seen


def check_links(root):
    # Only local inline links in the guides, evals and published skill Markdown.
    for source in [*root.glob("*.md"), *root.glob("evals/**/*.md"), *root.glob("skills/**/*.md")]:
        for line in prose(source.read_text()):
            line = re.sub(r"`[^`]+`", "", line)
            for dest in re.findall(r"\]\(([^)]+)\)", line):
                url = urlsplit(dest)
                if url.scheme or url.netloc:
                    continue
                target = (source.parent / unquote(url.path)).resolve() if url.path else source
                if not target.is_relative_to(root) or not target.is_file():
                    raise ValueError(f"{source}: missing target {dest}")
                if url.fragment and target.suffix == ".md" and unquote(url.fragment) not in anchors(target.read_text()):
                    raise ValueError(f"{source}: missing heading {dest}")


def check_groupings(config, names):
    """This collection assigns each shipped skill to one skills.sh section."""
    groups = config.get("groupings") if isinstance(config, dict) else None
    if not isinstance(groups, list) or not groups:
        raise ValueError("skills.sh.json: expected a nonempty groupings list")
    seen = set()
    for i, group in enumerate(groups):
        entries = group.get("skills") if isinstance(group, dict) else None
        if not isinstance(entries, list) or not entries or not all(isinstance(s, str) for s in entries):
            raise ValueError(f"skills.sh.json: invalid groupings[{i}].skills")
        for name in entries:
            if name in seen:
                raise ValueError(f"skills.sh.json: duplicate skill {name}")
            seen.add(name)
    if seen != set(names):
        raise ValueError(f"skills.sh.json: missing {sorted(set(names) - seen)}; unknown {sorted(seen - set(names))}")


def check_marketplace(root, names):
    for path, source in (
        (".claude-plugin/marketplace.json", "./skills"),
        (".agents/plugins/marketplace.json", {"source": "local", "path": "./skills"}),
    ):
        catalog = json.loads((root / path).read_text())
        entries = catalog.get("plugins", [])
        if (catalog.get("name") != "osovv" or len(entries) != 1
                or entries[0].get("name") != "vv-skills" or entries[0].get("source") != source):
            raise ValueError(f"{path}: expected vv-skills@osovv from ./skills")

    versions = [json.loads((root / "package.json").read_text()).get("version")]
    for client in ("claude", "antigravity"):
        manifest = root / "skills" / f".{client}-plugin/plugin.json"
        data = json.loads(manifest.read_text())
        expected = [f"./{name}" for name in sorted(names)] if client == "claude" else "./"
        if data.get("name") != "vv-skills" or data.get("skills") != expected:
            raise ValueError(f"{manifest}: expected vv-skills with skills {expected}")
        versions.append(data.get("version"))
    if not versions[0] or any(version != versions[0] for version in versions[1:]):
        raise ValueError("package.json and both plugin manifests must specify the same version")


def inventory(files, *, validate=True):
    """Return character counts for the description, body and all guides, plus sibling IDs per skill."""
    names = {path.split("/")[0] for path in files if path.count("/") == 1 and path.endswith("/SKILL.md")}
    result = {}
    for name in sorted(names):
        entry = name + "/SKILL.md"
        if not re.fullmatch(r"vv(-[a-z0-9]+)+", name) or len(name) > 64:
            raise ValueError(f"{entry}: invalid skill ID")
        text = files[entry].decode()
        header = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not header:
            raise ValueError(f"{entry}: missing frontmatter")
        meta = yaml.safe_load(header[1])
        if not isinstance(meta, dict) or meta.get("name") != name:
            raise ValueError(f"{entry}: set the frontmatter name to {name}")
        description = meta.get("description")
        if not isinstance(description, str) or not description.strip() or len(description) > 1024:
            raise ValueError(f"{entry}: description must be nonblank text of at most 1024 characters")
        body = text[header.end():].strip()
        guides = {key.removeprefix(name + "/"): value.decode() for key, value in files.items()
                  if key.startswith(name + "/references/") and key.endswith(".md")}
        routed = set(re.findall(r"references/[\w-]+\.md", "\n".join(prose(body))))
        if validate and routed != guides.keys():
            raise ValueError(f"{entry}: missing references {sorted(routed - guides.keys())}; "
                             f"unlinked references {sorted(guides.keys() - routed)}")
        content = "\n".join([description, body, *guides.values()])
        mentions = set()
        for line in prose(content):
            line = re.sub(r"https?://\S+", "", line)
            mentions.update(re.findall(r"(?<![\w-])vv-[a-z0-9]+(?:-[a-z0-9]+)*\b", line))
        if validate and mentions - names:
            raise ValueError(f"{entry}: unknown sibling IDs {sorted(mentions - names)}")
        result[name] = (len(description), len(body), sum(map(len, guides.values())), mentions - {name})
    return result


def report(current, base=None):
    lines = ["## Skill inventory (characters, not tokens or calls)", "",
             "Skill | Description | Body | Guides | Δ total | Sibling mentions",
             "---|---:|---:|---:|---:|---"]
    empty = (0, 0, 0, set())
    for name in sorted(set(current) | set(base or {})):
        new = current.get(name, empty)
        old = (base or {}).get(name, empty)
        delta = f"{sum(new[:3]) - sum(old[:3]):+d}" if base is not None else "—"
        edges = [("+" if base is not None and x not in old[3] else "") + x for x in sorted(new[3])]
        edges += ["−" + x for x in sorted(old[3] - new[3])]
        lines.append(f"{name} | {new[0]} | {new[1]} | {new[2]} | {delta} | {', '.join(edges) or '—'}")

    def totals(rows):
        return tuple(sum(v[i] for v in rows.values()) for i in range(3))

    desc, body, guides = totals(current)
    lines += ["", f"Catalog: {len(current)} skills, {desc} description characters. "
              f"Bodies: {body}. Guides: {guides}."]
    if base is not None:
        d, b, g = totals(base)
        lines.append(f"Δ descriptions {desc-d:+d}, bodies {body-b:+d}, guides {guides-g:+d}.")
    return "\n".join(lines)
