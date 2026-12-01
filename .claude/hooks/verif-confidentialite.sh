#!/usr/bin/env bash
# Hook PreToolUse (Bash) : bloque un `git commit` si les fichiers indexés
# contiennent des marqueurs de données confidentielles ou des secrets.
input=$(cat)
cmd=$(printf '%s' "$input" | python3 -c 'import sys,json;print(json.load(sys.stdin).get("tool_input",{}).get("command",""))' 2>/dev/null)
case "$cmd" in *"git commit"*) ;; *) exit 0 ;; esac

cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
tampons='(CONFIDENTIEL|CONFIDENTIAL|RESTRICTED|STRICTLY PRIVATE|DIFFUSION RESTREINTE)'
motif='(NOI[ -]?[0-9]{3,}|PO[ -]?n?°?[ -]?[0-9]{6,}|prix unitaire|unit price|-----BEGIN [A-Z ]*PRIVATE KEY|api[_-]?key[[:space:]]*[:=]|password[[:space:]]*[:=]|sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{30,})'
ajouts=$(git diff --cached -U0 --no-color -- . ':(exclude).claude/hooks' | grep '^+' | grep -v '^+++')
trouve=$( { printf '%s\n' "$ajouts" | grep -E "$tampons"; printf '%s\n' "$ajouts" | grep -iE "$motif"; } | head -5)
lourds=$(git diff --cached --name-only | grep -iE '\.(pdf|docx?|xlsx?|pptx|msg|eml|dwg|jpe?g|png|heic|mp4)$' | head -5)

if [ -n "$trouve$lourds" ]; then
  {
    echo "Commit bloqué — contenu potentiellement confidentiel détecté :"
    [ -n "$trouve" ] && echo "$trouve"
    [ -n "$lourds" ] && echo "Fichiers non autorisés : $lourds"
    echo "Retirer ces éléments (git restore --staged <fichier>) ou anonymiser avant de commiter."
  } >&2
  exit 2
fi
exit 0
