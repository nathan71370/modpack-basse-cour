"""Moteur du livre de quêtes FTB Quests : deux langues (français, anglais), identifiants stables,
un chapitre = un dictionnaire de données (voir tools/gen/chapters/FORMAT.md), validation stricte.

Un texte est soit une chaîne (identique dans les deux langues), soit un couple (français, anglais).
Les identifiants FTB sont dérivés d'une clé stable (chapitre/quête) : ajouter une quête ne change
pas l'identifiant des autres, donc la progression des joueurs survit aux mises à jour.
"""
import hashlib
import shutil
from pathlib import Path

LANGS = ("fr_fr", "en_us")


class Long(int):
    pass


class Dbl(float):
    pass


def snbt(v, ind=0):
    t = "\t" * ind
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, Long):
        return f"{int(v)}L"
    if isinstance(v, Dbl):
        return f"{float(v)}d"
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        return f"{v}d"
    if isinstance(v, str):
        return '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'
    if isinstance(v, list):
        if not v:
            return "[ ]"
        return "[\n" + "".join(f"{t}\t{snbt(x, ind + 1)}\n" for x in v) + f"{t}]"
    if isinstance(v, dict):
        out = "{\n"
        for k in sorted(v):
            key = k if k.replace("_", "").replace(".", "").isalnum() else '"' + k + '"'
            out += f"{t}\t{key}: {snbt(v[k], ind + 1)}\n"
        return out + f"{t}}}"
    raise TypeError(type(v))


def hid(key: str) -> str:
    """Identifiant FTB (16 chiffres hexadécimaux, premier chiffre de 0 à 7) dérivé d'une clé stable."""
    h = hashlib.sha1(key.encode()).hexdigest().upper()
    return "01234567"[int(h[0], 16) % 8] + h[1:16]


def both(v):
    """Texte -> (français, anglais)."""
    if isinstance(v, (tuple, list)):
        if len(v) != 2 or not all(isinstance(x, str) for x in v):
            raise ValueError(f"texte bilingue mal formé : {v!r}")
        return v[0], v[1]
    return v, v


SHAPES = {"circle", "square", "rsquare", "diamond", "pentagon", "hexagon", "octagon", "heart", "gear", "none"}


class Book:
    def __init__(self, items, entities, dimensions):
        self.items, self.entities, self.dimensions = set(items), set(entities), set(dimensions)
        self.lang = {l: {} for l in LANGS}
        self.groups = []      # (id, clé)
        self.chapters = []    # dictionnaires SNBT
        self.qids = {}        # "chapitre/quête" -> identifiant
        self.pending = []     # (dictionnaire de quête, clés de dépendances, chapitre) à résoudre à la fin
        self.errors = []
        self.count = 0
        self.ids = {}

    # ------------------------------------------------------------ outils
    def _id(self, key):
        i = hid(key)
        if i in self.ids and self.ids[i] != key:
            self.errors.append(f"collision d'identifiant entre {key} et {self.ids[i]}")
        self.ids[i] = key
        return i

    def _text(self, key, v):
        fr, en = both(v)
        self.lang["fr_fr"][key], self.lang["en_us"][key] = fr, en

    def _lines(self, key, v):
        if isinstance(v, (str, tuple)):
            v = [v]
        pairs = [both(x) for x in v]
        self.lang["fr_fr"][key] = [p[0] for p in pairs]
        self.lang["en_us"][key] = [p[1] for p in pairs]

    def _item(self, item, where):
        if item not in self.items:
            self.errors.append(f"{where} : objet inconnu {item}")

    # ------------------------------------------------------------ contenu
    def group(self, key, title):
        gid = self._id("groupe/" + key)
        self.groups.append((gid, key))
        self._text(f"chapter_group.{gid}.title", title)
        return gid

    def chapter(self, data):
        """Ajoute un chapitre décrit par un dictionnaire (voir chapters/FORMAT.md)."""
        slug = data["id"]
        where = f"chapitre {slug}"
        cid = self._id("chapitre/" + slug)
        gid = next((g for g, k in self.groups if k == data.get("group")), "")
        if data.get("group") and not gid:
            self.errors.append(f"{where} : groupe inconnu {data['group']}")
        self._item(data["icon"], where)
        ch = {"id": cid, "filename": slug, "group": gid, "order_index": len(self.chapters),
              "icon": {"id": data["icon"]}, "default_quest_shape": "", "default_hide_dependency_lines": False,
              "quest_links": [], "quests": []}
        self._text(f"chapter.{cid}.title", data["title"])
        if data.get("subtitle"):
            self._lines(f"chapter.{cid}.chapter_subtitle", data["subtitle"])
        seen_pos, seen_keys = {}, set()
        for q in data["quests"]:
            key = q["key"]
            w = f"{where}, quête {key}"
            if key in seen_keys:
                self.errors.append(f"{w} : clé en double")
            seen_keys.add(key)
            pos = (round(float(q["x"]) * 2), round(float(q["y"]) * 2))
            for other, okey in seen_pos.items():
                if abs(other[0] - pos[0]) < 2 and abs(other[1] - pos[1]) < 2:
                    self.errors.append(f"{w} : trop près de {okey} (au moins 1 case d'écart)")
            seen_pos[pos] = key
            qid = self._id(f"quete/{slug}/{key}")
            self.qids[f"{slug}/{key}"] = qid
            out = {"id": qid, "x": Dbl(q["x"]), "y": Dbl(q["y"]), "tasks": [], "rewards": []}
            for n, t in enumerate(q.get("tasks") or [("check",)]):
                out["tasks"].append(self._task(t, f"{slug}/{key}/t{n}", w))
            for n, r in enumerate(q.get("rewards", [("xp", 50)])):
                out["rewards"].append(self._reward(r, f"{slug}/{key}/r{n}", w))
            if q.get("icon"):
                self._item(q["icon"], w)
                out["icon"] = {"id": q["icon"]}
            if q.get("shape"):
                if q["shape"] not in SHAPES:
                    self.errors.append(f"{w} : forme inconnue {q['shape']}")
                out["shape"] = q["shape"]
            if q.get("size"):
                out["size"] = Dbl(q["size"])
            if q.get("optional"):
                out["optional"] = True
            if not q.get("title"):
                self.errors.append(f"{w} : titre manquant")
            else:
                self._text(f"quest.{qid}.title", q["title"])
            if q.get("subtitle"):
                self._text(f"quest.{qid}.quest_subtitle", q["subtitle"])
            if q.get("desc"):
                self._lines(f"quest.{qid}.quest_desc", q["desc"])
            ch["quests"].append(out)
            self.pending.append((out, list(q.get("deps", [])), slug, w))
            self.count += 1
        self.chapters.append(ch)
        return ch

    def _task(self, t, key, w):
        kind = t[0]
        tid = self._id("tache/" + key)
        if kind == "item":
            item = t[1]
            count = t[2] if len(t) > 2 else 1
            self._item(item, w)
            it = {"count": 1, "id": item}
            if len(t) > 3 and t[3]:
                it["components"] = t[3]
            out = {"id": tid, "type": "item", "item": it}
            if count > 1:
                out["count"] = Long(count)
            return out
        if kind == "check":
            if len(t) > 1 and t[1]:
                self._text(f"task.{tid}.title", t[1])
            return {"id": tid, "type": "checkmark"}
        if kind == "kill":
            if t[1] not in self.entities:
                self.errors.append(f"{w} : créature inconnue {t[1]}")
            return {"id": tid, "type": "kill", "entity": t[1], "value": Long(t[2] if len(t) > 2 else 1)}
        if kind == "dim":
            if t[1] not in self.dimensions:
                self.errors.append(f"{w} : dimension inconnue {t[1]}")
            return {"id": tid, "type": "dimension", "dimension": t[1]}
        self.errors.append(f"{w} : type de tâche inconnu {kind}")
        return {"id": tid, "type": "checkmark"}

    def _reward(self, r, key, w):
        rid = self._id("recompense/" + key)
        if r[0] == "xp":
            return {"id": rid, "type": "xp", "xp": int(r[1])}
        if r[0] == "item":
            self._item(r[1], w)
            return {"id": rid, "type": "item", "item": {"count": 1, "id": r[1]}, "count": int(r[2] if len(r) > 2 else 1)}
        self.errors.append(f"{w} : type de récompense inconnu {r[0]}")
        return {"id": rid, "type": "xp", "xp": 10}

    # ------------------------------------------------------------ écriture
    def resolve(self):
        for out, deps, slug, w in self.pending:
            ids = []
            for d in deps:
                full = d if "/" in d else f"{slug}/{d}"
                if full not in self.qids:
                    self.errors.append(f"{w} : dépendance inconnue {d}")
                else:
                    ids.append(self.qids[full])
            if ids:
                out["dependencies"] = ids
        self.pending = []

    def write(self, root: Path, title):
        self.resolve()
        q = root / "config/ftbquests/quests"
        shutil.rmtree(q, ignore_errors=True)
        (q / "chapters").mkdir(parents=True)
        (q / "lang").mkdir()
        self._text("file.0000000000000001.title", title)
        (q / "data.snbt").write_text(snbt({
            "default_autoclaim_rewards": "disabled", "default_consume_items": False, "default_quest_disable_jei": False,
            "default_quest_shape": "circle", "default_reward_team": False, "detection_delay": 20,
            "disable_gui": False, "drop_book_on_death": False, "drop_loot_crates": False,
            "emergency_items_cooldown": 300, "grid_scale": Dbl(0.5), "icon": {"id": "minecraft:egg"},
            "lock_message": "", "loot_crate_no_drop": {"boss": 0, "monster": 600, "passive": 4000},
            "pause_game": False, "progression_mode": "linear", "version": 13}) + "\n")
        (q / "chapter_groups.snbt").write_text(snbt({"chapter_groups": [{"id": g} for g, _ in self.groups]}) + "\n")
        for ch in self.chapters:
            (q / "chapters" / f"{ch['filename']}.snbt").write_text(snbt(ch) + "\n")
        for l in LANGS:
            (q / "lang" / f"{l}.snbt").write_text(snbt(self.lang[l]) + "\n")


GROUPS = [("filiere", ("La filière", "The Line")), ("tech", ("Mods techniques", "Tech Mods")),
          ("magie", ("Magie", "Magic")), ("aventure", ("Aventure", "Adventure")),
          ("vie", ("Vie de la base", "Base Life"))]


def load_chapters(folder: Path):
    """Charge les modules tools/gen/chapters/*.py (triés par nom) : chacun définit CHAPTER (un dictionnaire)."""
    import importlib.util
    out = []
    for f in sorted(folder.glob("*.py")):
        spec = importlib.util.spec_from_file_location("chapitre_" + f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        out.append(mod.CHAPTER)
    return out


def new_book(gen_dir: Path):
    import json
    k = json.loads((gen_dir / "known_items.json").read_text())
    b = Book(k["items"], k["entities"], k["dimensions"])
    for key, title in GROUPS:
        b.group(key, title)
    return b
