# Working in this vault together

This vault holds the notes and scripts of **Kurai: The Return**. The game itself is in Roblox Studio (Team Create), not here. Models, textures, pictures and films are not in the shared copy, so some pictures in notes stay empty.

## Set up, once
1. Make a free account on github.com, send the owner your GitHub name and accept the invitation.
2. Install Git (git-scm.com) and Obsidian (obsidian.md).
3. Open a terminal in the folder where you want the vault and run:
   `git clone https://github.com/TychoRequiem/kurai-vault`
   Git opens your browser once to log in.
4. In Obsidian: **Open folder as vault**, choose the folder `kurai-vault`.
5. **Settings > Community plugins**: turn them on, browse for **Git** (by Vinzent), install and enable it.
6. In the settings of that plugin: set the automatic commit-and-sync to **10** minutes, and turn on pulling when Obsidian starts.

Git asks for your name and email the first time. The email is visible to everyone in the vault; GitHub gives you a private address under Settings > Emails.

## Agreements
- Make your own notes in your own folder: `friends/<your name>/`. Then nobody gets in each other's way.
- `HANDOFF.md`, `TASK-QUEUE.md`, `WORK-PLAN.md` and `AGENTS.md` belong to the owner. Ideas for those: put them in your own folder.
- **Working with an AI agent?** Let it read `AGENTS.md` first. It has to say where it works before it changes anything (`tools/working.ps1`, folder `working/`), and stay away from places where another agent is busy until you both confirmed it is fine.
- Scripts here are copies. Changing one does nothing in the game; tell the owner what you changed.
- No passwords, keys or private details in the vault. Everyone who is invited can read everything, old versions too.
- Don't share the link or the contents with others: the game is in closed testing.

## If something goes wrong
- **"Conflict":** two people changed the same lines. Obsidian shows both versions between `<<<<<<<` and `>>>>>>>`. Keep the right one, delete the marks, save.
- **Something is gone:** every old version is kept on GitHub, under History of the file. Ask the owner if you are not sure.

Start reading at [[Home]] and [[GAME-PLAN]].
