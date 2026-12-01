#!/bin/bash
# Installe les outils pour coder sur un Mac.
# Relançable sans risque : chaque étape saute ce qui est déjà installé.
#
#   bash installer.sh

set -u

titre() { printf "\n\033[1;34m%s\033[0m\n" "$1"; }
ok()    { printf "  \033[32m✓\033[0m %s\n" "$1"; }
info()  { printf "  %s\n" "$1"; }

# demander "question" : vrai si la réponse commence par o (oui).
demander() {
  local rep
  printf "%s (o/n) " "$1"
  read -r rep </dev/tty
  [[ "$rep" =~ ^[oOyY] ]]
}

if [[ "$(uname)" != "Darwin" ]]; then
  echo "Ce script est fait pour macOS."
  exit 1
fi

cat <<'EOF'

Ce script installe :
  1. les outils en ligne de commande d'Apple (git compris)
  2. Homebrew, le gestionnaire d'outils
  3. git, gh (GitHub en ligne de commande), node, uv (Python)
  4. les apps VS Code, Claude et Claude Code
  5. ton identité git
  6. la connexion à GitHub
  7. un dossier ~/code pour tes projets
  8. deux réglages du Finder (si tu veux)

Il te demandera ton mot de passe du Mac : rien ne s'affiche quand tu tapes, c'est normal.

EOF
demander "On y va ?" || exit 0


titre "1. Outils en ligne de commande d'Apple"
if xcode-select -p >/dev/null 2>&1; then
  ok "déjà installés"
else
  xcode-select --install
  info "Une fenêtre s'est ouverte : clique sur Installer et attends la fin (10 à 20 minutes)."
  printf "  En attente"
  until xcode-select -p >/dev/null 2>&1; do printf "."; sleep 10; done
  echo
  ok "installés"
fi


titre "2. Homebrew"
trouver_brew() {
  if [[ -x /opt/homebrew/bin/brew ]]; then echo /opt/homebrew/bin/brew   # Mac Apple (M1, M2…)
  elif [[ -x /usr/local/bin/brew ]]; then echo /usr/local/bin/brew       # Mac Intel
  fi
}
BREW="$(trouver_brew)"
if [[ -n "$BREW" ]]; then
  ok "déjà installé"
else
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
  BREW="$(trouver_brew)"
  if [[ -z "$BREW" ]]; then
    echo "Homebrew ne s'est pas installé. Relis les messages au-dessus, puis relance ce script."
    exit 1
  fi
  ok "installé"
fi
eval "$("$BREW" shellenv)"
# Pour que chaque nouveau Terminal trouve brew et ce qu'il installe.
LIGNE="eval \"\$($BREW shellenv)\""
if ! grep -qsF "$LIGNE" "$HOME/.zprofile"; then
  printf '\n%s\n' "$LIGNE" >> "$HOME/.zprofile"
  ok "ajouté à ~/.zprofile"
fi


titre "3. Outils du terminal"
for outil in git gh node uv; do
  if brew list --formula "$outil" >/dev/null 2>&1; then
    ok "$outil déjà installé"
  else
    brew install "$outil" && ok "$outil installé"
  fi
done


titre "4. Apps"
# app <nom Homebrew> <chemin si installée à la main> <commande si installée à la main>
app() {
  if brew list --cask "$1" >/dev/null 2>&1 || [[ -n "$2" && -d "$2" ]] || { [[ -n "$3" ]] && command -v "$3" >/dev/null; }; then
    ok "$1 déjà installé"
  else
    brew install --cask "$1" && ok "$1 installé"
  fi
}
app visual-studio-code "/Applications/Visual Studio Code.app" ""
app claude             "/Applications/Claude.app"             ""
app claude-code        ""                                     claude


titre "5. Ton identité git"
if [[ -z "$(git config --global user.name)" ]]; then
  printf "  Ton prénom et ton nom : "
  read -r nom </dev/tty
  git config --global user.name "$nom"
fi
if [[ -z "$(git config --global user.email)" ]]; then
  printf "  Ton email (celui de ton compte GitHub) : "
  read -r email </dev/tty
  git config --global user.email "$email"
fi
git config --global init.defaultBranch main
ok "$(git config --global user.name) <$(git config --global user.email)>"


titre "6. Connexion à GitHub"
if gh auth status >/dev/null 2>&1; then
  ok "déjà connecté"
elif demander "  Te connecter maintenant ? (il faut un compte sur github.com)"; then
  gh auth login --hostname github.com --git-protocol https --web
  gh auth setup-git
else
  info "Plus tard : gh auth login"
fi


titre "7. Un dossier pour tes projets"
mkdir -p "$HOME/code"
ok "~/code (hors de Documents et du Bureau, que iCloud synchronise souvent)"


titre "8. Réglages du Finder"
if demander "  Afficher les extensions des fichiers (.html, .py) et la barre du chemin ?"; then
  defaults write NSGlobalDomain AppleShowAllExtensions -bool true
  defaults write com.apple.finder ShowPathbar -bool true
  killall Finder
  ok "fait"
fi


titre "Terminé"
cat <<'EOF'
  1. Ferme et rouvre le Terminal.
  2. Ouvre l'app Claude et connecte-toi.
  3. Tape « claude » dans le Terminal et connecte-toi aussi.
  4. Vérifie : git --version && node --version && gh auth status && claude --version

EOF
