from pathlib import Path
import json
import shutil
import sys

sys.path.insert(0, str(Path(r"c:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr_site\.claude\skills\sync-docs")))
import rewrite_doc_links as rdl

gitpr_root = Path(r"C:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr")
src_docs = gitpr_root / "docs"
site_docs = Path(r"c:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr_site\public\content\docs")
menu_path = Path(r"c:\Users\nataniel\projetos\pessoal\gitpr_projeto\gitpr_site\public\content\menu.json")

IGNORE_FILES = {"gitpr_landing_page.pdf", "logo.png", "logo.psd", "progit.pdf"}

def map_filename(name: str) -> str:
    if name.endswith(".es_es.md"):
        return name[:-9] + ".es.md"
    if name.endswith(".fr_fr.md"):
        return name[:-9] + ".fr.md"
    return name

def split_topic_lang(name: str):
    for suf, lang in [(".pt_br.md", "pt_br"), (".pt_pt.md", "pt_pt"), (".es.md", "es"), (".fr.md", "fr"), (".md", "en")]:
        if name.endswith(suf):
            return name[:-len(suf)], lang
    return name, None

# Collect source files (mapping README* -> readme*)
src_map = {}  # site_filename -> src_path
for p in sorted(src_docs.iterdir()):
    if p.is_file() and p.suffix == ".md" and p.name not in IGNORE_FILES:
        src_map[map_filename(p.name)] = p

for p in sorted(gitpr_root.iterdir()):
    if p.is_file() and p.name.startswith("README") and p.suffix == ".md":
        mapped = "readme" + map_filename(p.name)[len("README"):]
        src_map[mapped] = p

site_map = {}
legacy_files = []
for p in sorted(site_docs.iterdir()):
    if p.is_file() and p.suffix == ".md":
        if p.name.endswith(".es_es.md") or p.name.endswith(".fr_fr.md"):
            legacy_files.append(p.name)
        else:
            site_map[p.name] = p

src_topics = {}
for fn, p in src_map.items():
    t, l = split_topic_lang(fn)
    src_topics.setdefault(t, {})[l] = (fn, p)

site_topics = {}
for fn, p in site_map.items():
    t, l = split_topic_lang(fn)
    site_topics.setdefault(t, {})[l] = (fn, p)

added_topics = sorted(set(src_topics) - set(site_topics))
site_only_topics = sorted(set(site_topics) - set(src_topics))

copied_files = []
updated_files = []

for fn, src_p in sorted(src_map.items()):
    dst_p = site_docs / fn
    _, lang = split_topic_lang(fn)
    src_bytes = src_p.read_bytes()
    if not dst_p.exists():
        dst_p.write_bytes(src_bytes)
        copied_files.append(fn)
    else:
        expected = rdl.rewrite_text(src_bytes.decode("utf-8"), lang).encode("utf-8")
        if dst_p.read_bytes() != expected:
            dst_p.write_bytes(src_bytes)
            updated_files.append(fn)

# Re-scan site topics after sync
site_topics_after = {}
for p in sorted(site_docs.iterdir()):
    if p.is_file() and p.suffix == ".md" and not (p.name.endswith(".es_es.md") or p.name.endswith(".fr_fr.md")):
        t, l = split_topic_lang(p.name)
        site_topics_after.setdefault(t, set()).add(l)

all_langs = {"en", "pt_br", "pt_pt", "es", "fr"}
missing_langs = {t: sorted(all_langs - langs) for t, langs in sorted(site_topics_after.items()) if all_langs - langs}

menu = json.loads(menu_path.read_text(encoding="utf-8"))
menu_paths = set()
for lang_key, sections in menu.items():
    for sec in sections:
        for item in sec.get("items", []):
            p_val = item.get("path", "")
            if p_val.startswith("docs/"):
                menu_paths.add(p_val[len("docs/"):])

no_menu = [t for t in sorted(site_topics_after) if t not in menu_paths and t != "chat-interativo"]

print("ADDED_TOPICS:", added_topics)
print("SITE_ONLY_TOPICS:", site_only_topics)
print("LEGACY_FILES:", legacy_files)
print("COPIED_FILES:", copied_files)
print("UPDATED_FILES_COUNT:", len(updated_files))
print("UPDATED_TOPICS:", sorted({split_topic_lang(f)[0] for f in updated_files}))
print("MISSING_LANGS:", missing_langs)
print("NO_MENU:", no_menu)
