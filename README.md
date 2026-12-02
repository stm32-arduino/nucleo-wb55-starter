# Starter P-NUCLEO-WB55 pour Arduino

Modèle de dépôt pour programmer la carte **P-NUCLEO-WB55** (STM32WB55RG) en Arduino depuis un GitHub Codespace, sans rien installer : tout est dans l'image du Codespace (PlatformIO, core STM32duino, `STM32duinoBLE`), et compiler ne demande pas d'accès réseau.

## 1. Créer votre dépôt

1. Sur cette page, cliquez sur **« Use this template »**.
2. Choisissez **« Create a new repository »**, donnez-lui un nom, puis validez.

N'utilisez **pas** « Open in a codespace » : votre travail ne serait pas sauvegardé dans un dépôt à vous.

## 2. Ouvrir un Codespace

Dans **votre** nouveau dépôt : **Code** → onglet **Codespaces** → **Create codespace on main**. Le premier démarrage prend environ 2 minutes.

## 3. Les commandes

À taper dans le terminal du Codespace (la touche **Tab** complète les options, groupes et exemples) :

| Commande | Rôle |
| --- | --- |
| `nucleo-exemples [filtre]` | liste les exemples (`Base/...`, `BLE_Central/...`, `BLE_Peripheral/...`) |
| `nucleo-compiler [GROUPE/Exemple]` | compile votre programme (`src/`), ou un exemple tel quel (`nucleo-compiler Base/Blink`) |
| `nucleo-copier [--remplacer] GROUPE/Exemple` | copie un exemple dans `src/` pour le modifier |
| `nucleo-televerser` | prépare l'envoi du programme vers la carte |
| `nucleo-sauver ["message"]` | sauvegarde votre travail sur GitHub |

Ces actions existent aussi sous forme de **boutons dans la barre d'état** en bas (**Compiler**, **Compiler et téléverser**, **Téléverser**, **Sauver**), dans la **vue Tâches** de la barre latérale et dans le menu **Terminal** → **Run Task…** (`Ctrl+Shift+B` pour compiler). Les erreurs de compilation apparaissent aussi dans l'onglet **Problèmes**.

Pour commencer : lancez `nucleo-compiler`. Le programme de départ (`src/main.cpp`) fait clignoter la LED verte (`LED_GREEN`) et écrit `Bonjour P-NUCLEO-WB55 !` puis un compteur sur la liaison série (115200 bauds).

## 4. Envoyer le programme sur la carte

Branchez la carte par le port USB **ST-LINK** (elle apparaît comme un lecteur nommé **NODE_WB55RG**). Après `nucleo-compiler`, lancez `nucleo-televerser`, puis choisissez l'une des deux méthodes :

- **La page « Téléverser »** (Chrome ou Edge) : ouvrez l'adresse affichée dans un onglet, choisissez le lecteur **NODE_WB55RG** puis cliquez sur **Téléverser**. La même page inclut une **console série** (Web Serial, 115200 ou 9600 bauds).
- **Le glisser-déposer** (tous navigateurs) : dans l'explorateur de fichiers, clic droit sur `.nucleo/firmware.bin` → **Download**, puis glissez le fichier sur le lecteur **NODE_WB55RG**.

## 5. Sauvegarder et arrêter

- `nucleo-sauver "mon message"` enregistre votre travail sur GitHub.
- En fin de séance, arrêtez le Codespace (indicateur « Codespaces » en bas à gauche, puis « Stop Current Codespace ») : un Codespace allumé consomme votre quota.

## Un tuteur IA pour vous aider

Dans le panneau de discussion de VS Code (**Copilot Chat**), un tuteur IA vous aide à comprendre. Il **explique**, pose des questions, vous aide à lire une erreur de compilation et propose des quiz. Il ne **fait pas le travail à votre place** : il n'écrit pas votre programme, ne modifie aucun fichier et ne sauvegarde pas pour vous.

- La **complétion automatique** de Copilot est désactivée exprès (la complétion C++ classique de VS Code reste active).
- Les instructions du tuteur sont dans `AGENTS.md` et `.github/copilot-instructions.md`.
- Une garde (`.agents/garde-tuteur.py`) refuse les actions interdites au tuteur.
