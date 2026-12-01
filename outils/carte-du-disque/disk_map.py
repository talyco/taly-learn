#!/usr/bin/env python3
"""Carte du disque : où part la place sur ce Mac, et ce qui peut partir.

Scanne le dossier perso et quelques dossiers hors perso (Applications, Homebrew,
outils Xcode), repère caches, sorties de build, modèles, worktrees et projets
dormants, puis écrit une page HTML autonome : carte cliquable, recommandations
et script de nettoyage à copier. Rien n'est supprimé ici : on relit le script,
on le lance soi-même.

    python3 disk_map.py                         # scanne, écrit la page et l'ouvre
    python3 disk_map.py --save-scan scan.json   # garde aussi le scan brut
    python3 disk_map.py --from-scan scan.json   # régénère la page sans rescanner

Python 3.9+, bibliothèque standard uniquement.
"""
import argparse
import json
import os
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HOME = str(Path.home())
HERE = Path(__file__).resolve().parent
MB, GB = 10**6, 10**9
DAY = 86400

KEEP = 8 * MB        # sous ce seuil, un dossier rejoint « fichiers et petits dossiers »
MAX_KIDS = 80        # enfants gardés par dossier, les plus gros d'abord
BIG_FILE = 1 * GB
PAR_DEPTH = 2        # les sous-arbres de cette profondeur partent en parallèle
MIN_ITEM = 30 * MB   # en dessous, une recommandation ne vaut pas la ligne
IDLE_DAYS = 60       # projet « dormant »
WORKTREE_IDLE_DAYS = 14
STALE_DAYS = 365     # dossier « intouché »

EXTRA_ROOTS = {"/Applications": "Applications", "/opt/homebrew": "Homebrew",
               "/usr/local": "/usr/local", "/Library/Developer": "Outils Xcode"}
# Fichiers en ligne (Google Drive, Dropbox…) : les lister peut déclencher des téléchargements.
SKIP = {f"{HOME}/Library/CloudStorage"}

PROJECT_MARKERS = {"package.json", ".git", "pyproject.toml", "requirements.txt",
                   "Cargo.toml", "go.mod", "Gemfile", "pom.xml", "build.gradle"}
BUILD_DIRS = {".next", ".turbo", ".nuxt", ".svelte-kit", ".parcel-cache", ".open-next", ".angular"}
VENV_DIRS = {".venv", "venv", "env", ".env"}
# Dossiers dont on calcule la taille sans en garder le détail.
OPAQUE_NAMES = {"node_modules", "__pycache__", "site-packages"} | BUILD_DIRS
OPAQUE_SUFFIX = (".app", ".photoslibrary", ".framework", ".xcarchive", ".simruntime",
                 ".musiclibrary", ".tvlibrary", ".fcpbundle", ".imovielibrary", ".lrdata")


# ─── Scan ────────────────────────────────────────────────────────────────────

class Scanner:
    def __init__(self):
        self.seen = set()       # inodes déjà comptés (liens physiques : pnpm, Time Machine…)
        self.files = 0
        self.bytes = 0
        self.errors = 0
        self.denied = []
        self.mounts = []
        self.big_files = []     # [chemin, taille, mtime]
        self.downloads = []     # [chemin, taille, mtime, dossier ?]
        self.special = []       # [type, chemin, taille, activité du projet, extra]
        self.premade = {}
        self.dev = None

    def alloc(self, st):
        self.files += 1
        if st.st_nlink > 1:
            key = (st.st_dev, st.st_ino)
            if key in self.seen:
                return 0
            self.seen.add(key)
        b = st.st_blocks * 512  # taille réellement allouée, comme du (fichiers creux compris)
        self.bytes += b
        return b

    def deny(self, path):
        self.errors += 1
        if len(self.denied) < 200:
            self.denied.append(path)

    def is_opaque(self, path, name):
        return (name in OPAQUE_NAMES or name.endswith(OPAQUE_SUFFIX)
                or (name in VENV_DIRS and os.path.exists(path + "/pyvenv.cfg")))

    def du(self, path):
        """Taille et dernière modification d'un dossier, sans détail."""
        total, latest, stack = 0, 0.0, [path]
        while stack:
            p = stack.pop()
            try:
                it = os.scandir(p)
            except OSError:
                self.deny(p)
                continue
            with it:
                for e in it:
                    try:
                        if e.is_dir(follow_symlinks=False):
                            stack.append(e.path)
                        else:
                            st = e.stat(follow_symlinks=False)
                            total += self.alloc(st)
                            latest = max(latest, st.st_mtime)
                    except OSError:
                        self.errors += 1
        return total, latest

    def subdir_ok(self, entry):
        if entry.path in SKIP:
            return False
        if entry.stat(follow_symlinks=False).st_dev != self.dev:
            self.mounts.append(entry.path)
            return False
        return True

    def activity(self, path, entries):
        """Dernière trace d'activité d'un projet : premier niveau et index git."""
        latest = 0.0
        for e in entries:
            if e.name == ".DS_Store" or e.name in OPAQUE_NAMES or e.name in VENV_DIRS:
                continue
            try:
                if e.name == ".git" and e.is_dir(follow_symlinks=False):
                    for f in ("index", "logs/HEAD", "FETCH_HEAD"):
                        try:
                            latest = max(latest, os.stat(f"{path}/.git/{f}").st_mtime)
                        except OSError:
                            pass
                    continue
                latest = max(latest, e.stat(follow_symlinks=False).st_mtime)
            except OSError:
                pass
        return latest

    def scan(self, path, name, depth):
        if depth and self.is_opaque(path, name):
            size, latest = self.du(path)
            return {"n": name, "s": size, "m": int(latest), "o": 1}
        try:
            with os.scandir(path) as it:
                entries = list(it)
        except OSError:
            self.deny(path)
            return {"n": name, "s": 0, "x": 1}
        names = {e.name for e in entries}
        project = bool(names & PROJECT_MARKERS) and depth > 0 and name != ".git"
        activity = self.activity(path, entries) if project else None
        in_downloads = path == f"{HOME}/Downloads"
        kids, files, latest = [], 0, 0.0
        for e in entries:
            try:
                if e.is_dir(follow_symlinks=False):
                    if not self.subdir_ok(e):
                        continue
                    node = self.premade.pop(e.path, None)
                    if node is None:
                        node = self.scan(e.path, e.name, depth + 1)
                    kids.append(node)
                    latest = max(latest, node.get("m", 0))
                    if project and (e.name == "node_modules" or e.name in BUILD_DIRS
                                    or (e.name in VENV_DIRS and node.get("o"))):
                        kind = "node_modules" if e.name == "node_modules" else (
                            "build" if e.name in BUILD_DIRS else "venv")
                        self.special.append([kind, e.path, node["s"], activity, None])
                    if in_downloads and node["s"] >= 50 * MB:
                        self.downloads.append([e.path, node["s"], node.get("m", 0), 1])
                else:
                    st = e.stat(follow_symlinks=False)
                    b = self.alloc(st)
                    files += b
                    latest = max(latest, st.st_mtime)
                    if b >= KEEP:
                        kids.append({"n": e.name, "s": b, "m": int(st.st_mtime), "f": 1})
                    if b >= BIG_FILE:
                        self.big_files.append([e.path, b, st.st_mtime])
                    if in_downloads and b >= 20 * MB:
                        self.downloads.append([e.path, b, st.st_mtime, 0])
            except OSError:
                self.errors += 1
        size = files + sum(k["s"] for k in kids if not k.get("f"))
        node = {"n": name, "s": size, "m": int(latest)}
        kept = sorted((k for k in kids if k["s"] >= KEEP), key=lambda k: -k["s"])[:MAX_KIDS]
        if kept:
            node["c"] = kept
        if project:
            node["p"] = 1
            node["a"] = int(activity)
            gitdir = self.worktree_gitdir(path, names)
            if gitdir:
                node["w"] = 1
                self.special.append(["worktree", path, size, activity, gitdir])
        return node

    @staticmethod
    def worktree_gitdir(path, names):
        """Un worktree git a un fichier .git (pas un dossier) qui pointe vers <repo>/.git/worktrees/<nom>."""
        if ".git" not in names or not os.path.isfile(path + "/.git"):
            return None
        try:
            with open(path + "/.git") as f:
                line = f.readline().strip()
        except OSError:
            return None
        gitdir = line.removeprefix("gitdir:").strip()
        return gitdir if "/worktrees/" in gitdir else None

    def tasks(self, path, depth):
        """Dossiers de profondeur PAR_DEPTH (ou opaques avant) : les unités de travail du pool."""
        out = []
        try:
            with os.scandir(path) as it:
                entries = list(it)
        except OSError:
            return out
        for e in entries:
            try:
                if not e.is_dir(follow_symlinks=False) or not self.subdir_ok(e):
                    continue
            except OSError:
                continue
            if depth + 1 >= PAR_DEPTH or self.is_opaque(e.path, e.name):
                out.append((e.path, e.name, depth + 1))
            else:
                out.extend(self.tasks(e.path, depth + 1))
        return out

    def scan_root(self, path, label, pool):
        try:
            self.dev = os.stat(path).st_dev
        except OSError:
            return None
        jobs = self.tasks(path, 0)
        for job, node in zip(jobs, pool.map(lambda j: self.scan(*j), jobs)):
            self.premade[job[0]] = node
        mounts = len(self.mounts)
        node = self.scan(path, label, 0)
        del self.mounts[mounts:]  # premiers niveaux déjà vus par tasks()
        node["path"] = path
        return node


def disk_stats():
    st = os.statvfs("/System/Volumes/Data" if os.path.exists("/System/Volumes/Data") else "/")
    return st.f_blocks * st.f_frsize, st.f_bavail * st.f_frsize


def ollama_models():
    """Modèles Ollama installés, taille lue dans leur manifeste."""
    out = []
    for f in Path(HOME, ".ollama/models/manifests").glob("*/*/*/*"):
        try:
            data = json.loads(f.read_text())
        except (OSError, ValueError):
            continue
        size = sum(layer.get("size", 0) for layer in data.get("layers", []))
        reg, ns, model, tag = f.parts[-4:]
        name = f"{model}:{tag}" if ns == "library" else f"{ns}/{model}:{tag}"
        if reg != "registry.ollama.ai":
            name = f"{reg}/{name}"
        out.append({"name": name, "size": size, "mtime": f.stat().st_mtime})
    return out


def simulator_runtimes():
    """Runtimes du simulateur iOS (hors dossier perso), avec taille et dernier usage."""
    try:
        out = subprocess.run(["xcrun", "simctl", "runtime", "list", "-j"],
                             capture_output=True, text=True, timeout=30)
        data = json.loads(out.stdout or "{}")
    except (OSError, ValueError, subprocess.SubprocessError):
        return []
    return [{"id": r.get("identifier"), "size": r.get("sizeBytes", 0), "last_used": r.get("lastUsedAt"),
             "name": f"{r.get('platformIdentifier', '').split('.')[-1]} {r.get('version', '')}".strip()}
            for r in data.values() if r.get("deletable", True)]


def scan_disk(threads):
    sc = Scanner()
    started = time.time()
    done = threading.Event()

    def progress():
        while not done.wait(5):
            print(f"  … {sc.files:,} fichiers, {sc.bytes / GB:.0f} Go".replace(",", " "), file=sys.stderr, flush=True)

    threading.Thread(target=progress, daemon=True).start()
    roots = []
    with ThreadPoolExecutor(threads) as pool:
        for path, label in [(HOME, "Dossier perso")] + list(EXTRA_ROOTS.items()):
            if not os.path.isdir(path):
                continue
            print(f"Scan de {path}", file=sys.stderr, flush=True)
            node = sc.scan_root(path, label, pool)
            if node and node["s"]:
                roots.append(node)
    done.set()
    total, free = disk_stats()
    return {
        "meta": {"scanned_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "duration": round(time.time() - started, 1),
                 "files": sc.files, "errors": sc.errors, "home": HOME, "host": os.uname().nodename,
                 "disk_total": total, "disk_free": free},
        "roots": roots,
        "special": sc.special,
        "big_files": sc.big_files,
        "downloads": sc.downloads,
        "denied": sc.denied,
        "mounts": sc.mounts,
        "ollama": ollama_models(),
        "simulator_runtimes": simulator_runtimes(),
    }


# ─── Analyse : catégories et recommandations ─────────────────────────────────

# Dossier → catégorie (chemins relatifs au dossier perso, ou absolus) ; les enfants héritent.
CATEGORIES = {
    "Documents": "docs", "Desktop": "docs", "Pictures": "docs", "Movies": "docs",
    "Music": "docs", "Downloads": "docs",
    "Workspace": "code", "Projects": "code", "Developer": "code", "dev": "code", "code": "code", "GitHub": "code",
    ".ollama": "ai", ".cache/huggingface": "ai", ".lmstudio": "ai", ".cache/lm-studio": "ai",
    ".cache/whisper": "ai", "Library/Application Support/Google/Chrome/OptGuideOnDeviceModel": "ai",
    "Library/Developer": "sdk", "Library/Android": "sdk", ".android": "sdk", "/Library/Developer": "sdk",
    ".npm": "cache", ".yarn": "cache", ".bun": "cache", ".cache": "cache", "Library/Caches": "cache",
    ".gradle": "cache", ".m2": "cache", ".cargo": "cache", "go/pkg": "cache", ".pnpm-store": "cache",
    "Library/pnpm": "cache", "opt/anaconda3/pkgs": "cache", "anaconda3/pkgs": "cache", "miniconda3/pkgs": "cache",
    "Library/Application Support": "apps", "Library/Containers": "apps", "Library/Group Containers": "apps",
    "/Applications": "apps", "Library/Containers/com.docker.docker": "other",
}

# Noms de dossiers de cache dans les données d'apps (Electron, Chromium…).
APP_CACHE_NAMES = {"Cache", "Caches", "Code Cache", "GPUCache", "CachedData", "CachedExtensionVSIXs",
                   "CacheStorage", "DawnCache", "DawnGraphiteCache", "DawnWebGPUCache", "ShaderCache",
                   "GrShaderCache", "component_crx_cache", "crx_cache", "logs"}
BROWSER_CACHES = ["Library/Caches/Google", "Library/Caches/Firefox", "Library/Caches/Mozilla",
                  "Library/Caches/Comet", "Library/Caches/BraveSoftware", "Library/Caches/com.microsoft.edgemac",
                  "Library/Caches/com.apple.Safari"]
DEV_CACHES = ["Library/Caches/pip", "Library/Caches/Yarn", ".yarn/berry/cache", "Library/Caches/ms-playwright",
              "Library/Caches/pypoetry", "Library/Caches/node-gyp", "Library/Caches/typescript",
              "Library/Caches/CocoaPods", "Library/Caches/go-build", ".bun/install/cache", ".gradle/caches",
              ".gradle/wrapper/dists", ".m2/repository", ".cargo/registry", ".cargo/git", ".nvm/.cache",
              ".pnpm-store", "Library/pnpm/store"]
# Sans HOMEBREW_NO_AUTOREMOVE, brew cleanup désinstalle aussi les dépendances « orphelines » :
# il peut retirer un python@3.x jugé inutile et casser tous les venvs construits dessus.
CACHE_COMMANDS = {".cache/uv": "uv cache clean",
                  "Library/Caches/Homebrew": "HOMEBREW_NO_AUTOREMOVE=1 brew cleanup --prune=all",
                  "Library/pnpm/store": "pnpm store prune", ".pnpm-store": "pnpm store prune",
                  "go/pkg/mod": "go clean -modcache"}
XCODE = {"Library/Developer/Xcode/DerivedData": ("derived-data", "DerivedData de Xcode",
                                                 "Sorties de build Xcode, refaites à la prochaine compilation."),
         "Library/Developer/Xcode/iOS DeviceSupport": ("device-support", "Symboles des appareils iOS",
                                                       "Recréés au prochain branchement de l'appareil."),
         "Library/Developer/CoreSimulator/Caches": ("simulator-caches", "Caches du simulateur iOS",
                                                    "Le simulateur les reconstruit.")}


def ago(ts, now):
    days = int((now - ts) / DAY) if ts else 0
    if days < 1:
        return "aujourd'hui"
    if days < 60:
        return f"{days} j"
    if days < 730:
        return f"{days // 30} mois"
    return f"{days // 365} ans"


class Analysis:
    def __init__(self, scan):
        global HOME
        HOME = scan["meta"]["home"]
        self.scan = scan
        self.now = time.mktime(time.strptime(scan["meta"]["scanned_at"], "%Y-%m-%dT%H:%M:%S"))
        self.index = {}
        self.recs = []
        self.claimed = set()  # chemins déjà proposés, pour ne pas lister deux fois le même cache
        self.tree = {"n": "Mac", "s": sum(r["s"] for r in scan["roots"]), "c": scan["roots"]}
        for r in scan["roots"]:
            r["n"] = "Dossier perso" if r["path"] == HOME else EXTRA_ROOTS.get(r["path"], r["path"])
            self.walk(r, r["path"], "other")

    def abs(self, rel):
        return rel if rel.startswith("/") else f"{HOME}/{rel}"

    def walk(self, node, path, parent_cat):
        self.index[path] = node
        rel = path[len(HOME) + 1:] if path.startswith(HOME + "/") else path
        cat = CATEGORIES.get(rel, parent_cat)
        if node.get("p") and cat in ("docs", "other"):
            cat = "code"
        if cat != parent_cat:
            node["t"] = cat
        for c in node.get("c", []):
            self.walk(c, f"{path}/{c['n']}", cat)

    def size(self, path):
        node = self.index.get(path)
        return node["s"] if node else 0

    def item(self, path, cmd=None, note=None, size=None):
        return {"path": path, "size": self.size(path) if size is None else size,
                "cmd": cmd or f"rm -rf {q(path)}", "note": note}

    def add(self, rid, title, safe, why, items, warn=None, min_item=MIN_ITEM, preselect=None):
        """preselect : coché d'office ; par défaut, tout ce qui est sûr."""
        items = [i for i in items if i["size"] >= min_item and i["path"] not in self.claimed]
        if not items:
            return
        items.sort(key=lambda i: -i["size"])
        self.claimed.update(i["path"] for i in items)
        self.recs.append({"id": rid, "title": title, "safe": safe, "why": why, "warn": warn, "items": items,
                          "preselect": safe if preselect is None else preselect})

    def build(self):
        now, H = self.now, HOME
        sp = self.scan["special"]

        # Sûr : caches que les outils recréent seuls.
        self.add("npm", "Cache npm", True,
                 "Paquets déjà téléchargés par npm et npx : ils reviennent seuls au prochain install.",
                 [self.item(self.abs(p)) for p in (".npm/_cacache", ".npm/_npx")])
        # Caches de confort : sûrs, mais pas cochés d'office, la navigation ralentit le temps qu'ils se refassent.
        self.add("browsers", "Caches des navigateurs", True,
                 "Pages, images et scripts gardés pour aller plus vite. Ni connexions, ni mots de passe, "
                 "ni historique n'y sont : les sites se rechargent juste plus lentement quelques jours.",
                 [self.item(self.abs(p)) for p in BROWSER_CACHES], warn="Ferme les navigateurs avant.",
                 preselect=False)
        dev = [self.item(self.abs(p), cmd=CACHE_COMMANDS.get(p)) for p in dict.fromkeys(DEV_CACHES + list(CACHE_COMMANDS))]
        cache_dir = self.index.get(self.abs(".cache"), {})
        for c in cache_dir.get("c", []):
            p = f"{H}/.cache/{c['n']}"
            if c["n"] not in ("huggingface", "lm-studio", "whisper") and not any(i["path"] == p for i in dev):
                dev.append(self.item(p))
        self.add("dev-caches", "Caches des outils de dev", True,
                 "pip, Yarn, uv, Homebrew, Playwright… : des téléchargements que chaque outil refait à la demande.",
                 dev)
        for rel, (rid, title, why) in XCODE.items():
            self.add(rid, title, True, why, [self.item(self.abs(rel))])
        for root in ("opt/anaconda3", "anaconda3", "miniconda3", "opt/miniconda3"):
            p = self.abs(root)
            self.add("conda", "Paquets conda en cache", True, "Archives de paquets déjà installés.",
                     [self.item(p + "/pkgs", cmd=f"{q(p + '/bin/conda')} clean --all -y")])
        self.add("build", "Sorties de build (.next, .turbo…)", True,
                 "Fichiers générés par les builds, refaits au prochain lancement.",
                 [self.item(p, note=f"projet touché il y a {ago(a, now)}") for k, p, s, a, _ in sp if k == "build"])
        self.add("app-caches", "Caches des apps", True,
                 "Caches de Slack, Teams, VS Code, Notion… Comptes et réglages restent : les apps sont plus "
                 "lentes au démarrage et retéléchargent leurs contenus hors ligne.",
                 self.app_caches(), warn="Ferme les apps concernées avant.", min_item=50 * MB, preselect=False)
        self.add("logs", "Journaux des apps", True, "Logs anciens, inutiles sauf pour déboguer.",
                 [self.item(self.abs("Library/Logs"))], min_item=200 * MB)

        # À vérifier : ça se récupère, mais pas tout seul, ou c'est peut-être encore utile.
        docker = self.abs("Library/Containers/com.docker.docker/Data/vms/0/data/Docker.raw")
        if self.size(docker):
            mtime = self.index[docker].get("m", 0)
            self.add("docker", "Disque virtuel Docker", False,
                     "Images, conteneurs et cache de build. La commande garde les volumes.",
                     [self.item(docker, cmd="docker system prune -a -f", note=f"dernier usage il y a {ago(mtime, now)}")],
                     warn="Docker Desktop doit tourner. Gain réel souvent moindre ; pour tout vider : Docker Desktop › Troubleshoot › Clean / Purge data.")
        models = self.scan.get("ollama", [])
        if models:
            p = self.abs(".ollama/models")
            self.add("ollama", "Modèles Ollama", False, "Modèles de langage locaux, à retélécharger si besoin.",
                     [self.item(p, cmd=f"ollama rm {m['name']}", size=m["size"],
                                note=f"{m['name']}, téléchargé il y a {ago(m['mtime'], now)}") for m in models])
        self.add("chrome-ai", "Modèle IA embarqué de Chrome", False,
                 "Gemini Nano, téléchargé par Chrome pour ses fonctions IA locales.",
                 [self.item(self.abs("Library/Application Support/Google/Chrome/OptGuideOnDeviceModel"))],
                 warn="Chrome peut le retélécharger tant que ses fonctions IA locales sont actives.")
        self.add("git-lfs", "Caches Git LFS", False,
                 "Anciennes versions des gros fichiers suivis par LFS. git lfs prune ne garde que ce qui sert aux commits récents.",
                 [self.item(p, cmd=f"git -C {q(p[:-len('/.git/lfs')])} lfs prune", note="gain réel ≤ taille affichée")
                  for p, n in self.index.items() if p.endswith("/.git/lfs")], min_item=300 * MB)
        self.add("worktrees", "Worktrees git", False,
                 "Copies de travail créées pour des branches (Claude, Codex…). git refuse de retirer un worktree qui a des modifs non commitées.",
                 [self.item(p, cmd=f"git -C {q(x.split('/.git/worktrees/')[0])} worktree remove {q(p)}",
                            note=f"touché il y a {ago(a, now)}")
                  for k, p, s, a, x in sp if k == "worktree" and a and now - a > WORKTREE_IDLE_DAYS * DAY])
        self.add("node-modules", "node_modules des projets dormants", False,
                 f"Projets sans activité depuis plus de {IDLE_DAYS} jours : npm install les recrée.",
                 [self.item(p, note=f"projet touché il y a {ago(a, now)}")
                  for k, p, s, a, _ in sp if k == "node_modules" and a and now - a > IDLE_DAYS * DAY
                  and not p.startswith(H + "/.npm/")])
        self.add("venvs", "Environnements Python dormants", False,
                 f"venv de projets sans activité depuis plus de {IDLE_DAYS} jours, recréables avec pip install.",
                 [self.item(p, note=f"projet touché il y a {ago(a, now)}")
                  for k, p, s, a, _ in sp if k == "venv" and a and now - a > IDLE_DAYS * DAY])
        self.add("stale", "Dossiers intouchés depuis plus d'un an", False,
                 "Rien n'y a été modifié depuis plus d'un an. Mis à la corbeille, pas effacés.",
                 self.stale_dirs(), warn="Archive-les ailleurs (disque externe, Drive) si tu veux les garder.",
                 min_item=500 * MB)
        self.add("big-files", "Gros fichiers anciens", False, "Fichiers de plus de 1 Go non modifiés depuis 30 jours. Mis à la corbeille.",
                 [self.item(p, cmd=f"mv {q(p)} \"$HOME/.Trash/\"", note=f"modifié il y a {ago(m, now)}")
                  for p, s, m in self.scan["big_files"] if now - m > 30 * DAY and not self.covered(p)
                  and "/.git/" not in p  # un pack git déplacé casse le dépôt
                  and not p.startswith((H + "/.ollama/", H + "/Library/Application Support/Claude/"))])
        self.add("downloads", "Téléchargements volumineux", False, "Gros fichiers et dossiers de Téléchargements. Mis à la corbeille.",
                 [self.item(p, cmd=f"mv {q(p)} \"$HOME/.Trash/\"", size=s, note=f"il y a {ago(m, now)}")
                  for p, s, m, _ in self.scan["downloads"] if now - m > 7 * DAY], min_item=50 * MB)
        trash = self.index.get(self.abs(".Trash"))
        if trash and not trash.get("x"):
            self.add("trash", "Corbeille", False, "Fichiers déjà mis à la corbeille.",
                     [self.item(self.abs(".Trash"), cmd="osascript -e 'tell application \"Finder\" to empty trash'")],
                     warn="Définitif : jette un œil avant.", min_item=100 * MB)
        self.mark()
        return self.recs

    def covered(self, path):
        return any(path == c or path.startswith(c + "/") for c in self.claimed)

    def app_caches(self):
        """Dossiers de cache dans les données d'apps, hors Claude (qui peut faire tourner ce scan) et Docker (à part)."""
        out = []
        roots = [self.abs("Library/Application Support"), self.abs("Library/Caches")]
        cont = self.index.get(self.abs("Library/Containers"), {})
        roots += [f"{self.abs('Library/Containers')}/{c['n']}/Data/Library/Caches" for c in cont.get("c", [])
                  if c["n"] != "com.docker.docker"]

        def visit(node, path, depth):
            if node.get("f") or "/Claude" in path or "/com.docker.docker" in path:
                return
            if (node["n"] in APP_CACHE_NAMES or "cache" in node["n"].lower()) and depth > 0:
                out.append(self.item(path))
                return
            if depth < 5:
                for c in node.get("c", []):
                    visit(c, f"{path}/{c['n']}", depth + 1)

        for r in roots:
            node = self.index.get(r)
            if not node:
                continue
            if r.endswith("/Library/Caches"):
                # Un cache d'app entier, sauf ceux d'Apple que le système gère lui-même.
                for c in node.get("c", []):
                    name = c["n"].lower()
                    if not c.get("f") and not name.startswith(("com.apple.", "cloudkit", "claude", "com.anthropic")):
                        out.append(self.item(f"{r}/{c['n']}"))
            else:
                visit(node, r, 0)
        return out

    def stale_dirs(self):
        """Plus hauts dossiers sans modification depuis un an, là où vivent les fichiers perso."""
        out, limit = [], self.now - STALE_DAYS * DAY
        bases = [(self.abs(p), d) for p, d in (("Workspace", 3), ("code", 2), ("Projects", 2), ("Developer", 2),
                                                  ("GitHub", 2), ("dev", 2), ("Documents", 2), ("Desktop", 2),
                                                  ("Movies", 1), ("Downloads", 1))]
        bases.append((HOME, 1))  # dossiers cachés oubliés : .minikube, .vagrant.d…

        def visit(node, path, depth):
            if node.get("f") or node.get("x"):
                return
            if node.get("m", self.now) < limit and node["s"] >= 500 * MB:
                out.append(self.item(path, cmd=f"mv {q(path)} \"$HOME/.Trash/\"",
                                     note=f"intouché depuis {ago(node['m'], self.now)}"))
                return
            if depth > 0:
                for c in node.get("c", []):
                    visit(c, f"{path}/{c['n']}", depth - 1)

        for base, depth in bases:
            node = self.index.get(base)
            if not node:
                continue
            for c in node.get("c", []):
                p = f"{base}/{c['n']}"
                if base == HOME and (not c["n"].startswith(".") or c["n"] in (".Trash", ".npm", ".cache", ".ollama")):
                    continue
                visit(c, p, depth - 1)
        return out

    def mark(self):
        """Pose sur les nœuds de la carte le statut de la recommandation qui les vise."""
        for rec in self.recs:
            for i, it in enumerate(rec["items"]):
                node = self.index.get(it["path"])
                if node is not None and "r" not in node:
                    node["r"] = "s" if rec["safe"] else "v"
                    node["ri"] = f"{rec['id']}:{i}"


# Dossiers que macOS ne laisse lire qu'avec l'accès complet au disque.
PROTECTED = {"Pictures/Photos Library.photoslibrary": "Photos", "Library/Mail": "Mail",
             "Library/Messages": "Messages", "Library/Safari": "Safari", ".Trash": "la Corbeille"}


def q(path):
    """Chemin entre guillemets pour zsh, avec $HOME devant quand il y est."""
    rel = path[len(HOME):] if path == HOME or path.startswith(HOME + "/") else None
    body = (path if rel is None else rel).replace("\\", "\\\\").replace('"', '\\"').replace("$", "\\$").replace("`", "\\`")
    return f'"$HOME{body}"' if rel is not None else f'"{body}"'


def render(scan, out):
    analysis = Analysis(scan)
    recs = analysis.build()
    m = scan["meta"]
    data = {
        "meta": {**m, "scanned": analysis.tree["s"], "used": m["disk_total"] - m["disk_free"]},
        "tree": analysis.tree,
        "recs": recs,
        "denied": [label for rel, label in PROTECTED.items() if f"{HOME}/{rel}" in scan["denied"]],
    }
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = (HERE / "template.html").read_text().replace("/*__DATA__*/null", payload)
    Path(out).write_text(html)
    return recs


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", default=str(HERE / "carte-du-disque.html"))
    ap.add_argument("--save-scan")
    ap.add_argument("--from-scan")
    ap.add_argument("--threads", type=int, default=12)
    ap.add_argument("--no-open", action="store_true")
    args = ap.parse_args()

    if args.from_scan:
        with open(args.from_scan) as f:
            scan = json.load(f)
    else:
        scan = scan_disk(args.threads)
        m = scan["meta"]
        print(f"{m['files']:,} fichiers en {m['duration']} s, {m['errors']} dossiers illisibles".replace(",", " "),
              file=sys.stderr)
        if args.save_scan:
            with open(args.save_scan, "w") as f:
                json.dump(scan, f, separators=(",", ":"))
    recs = render(scan, args.out)
    safe = sum(i["size"] for r in recs if r["safe"] for i in r["items"])
    review = sum(i["size"] for r in recs if not r["safe"] for i in r["items"])
    print(f"{len(recs)} recommandations : {safe / GB:.1f} Go sûrs, {review / GB:.1f} Go à vérifier".replace(".", ","),
          file=sys.stderr)
    print(f"Page : {args.out}", file=sys.stderr)
    if not args.no_open:
        subprocess.run(["open", args.out])


if __name__ == "__main__":
    main()
