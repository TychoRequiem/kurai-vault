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

## Start working with Claude Code
1. Do steps 1 to 3 above first, so the folder `kurai-vault` is on your PC.
2. Open the Claude desktop app, go to the **Code** tab, start a new session and choose the folder `kurai-vault`.
3. Send this as your first message, with your own name and job filled in:

> Run git pull, then read AGENTS.md, SHARED-VAULT.md and the top of HANDOFF.md. I am NAME, a friend of the owner. Follow the rule "Say where you work": first run tools/working.ps1 list, then put up your sign before you change anything. My notes go in friends/NAME. Today I want to work on: JOB.

4. When you stop, send: "Take your sign down, commit your work and push it."

- **Notes, plans and scripts** work straight away.
- **Working in the game itself** needs more: the owner gives you edit rights in Team Create, you open the place in Roblox Studio, and you connect Studio to Claude (Studio's assistant settings, MCP server). Agree with the owner on who does what: Studio keeps only the last change to a script, without a warning.
- The owner's extra skills, the Roblox library, models and pictures are not in this copy. If a note points to one that is missing, ask the owner.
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
