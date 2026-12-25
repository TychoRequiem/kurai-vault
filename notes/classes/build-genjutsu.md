---
tags: [classes]
date: 2026-12-20
---
# Build: Genjutsu kit (2026-12-20)
Plan: [[plan-kit-genjutsu]] · shared: [[build-kit-shared]]. No playtest (compile-checked only).

## Done
- `ServerScriptService.Kurai.Abilities.Genjutsu` (462 lines): `execute(ctx)` for Glare, False Image, Hallucination, Blackout, Mirage, Bind, Puppet Mind, Haunting Melody, Torment + all modifiers (Lingering/Quick/Area/Deep/Subtle/Layered/Mind Lock/Resonance/Drain via part values). Backup: `ServerStorage.KuraiCombatOld.Genjutsu_placeholder_2026-12-20`.
- Victim state = `Effects.KuraiGenjutsu` Folder (attrs Kind, Caster, EndsAt, Strong, Presses, LockUntil, Subtle, Offset, Drift, Layer, Resonance); one per victim, strong replaces light only (Bind), `KuraiGenImmuneUntil` 3 s after end.
- Caps light 6 s / strong 2.5 s after all mults; light breaks on damage; X press costs 10 chakra, rate-limit 6/s via `Kit.setBreakHandler`.
- Passives: Mind's Eye (+20% cast / -30% received), Illusionist +30% single, Sound Weaver Area radius +50%, Tormentor 3 chakra/s drain (0.5 s ticks). `M.hooks.damageMult` = Resonance (squadmates +15%).
- Cleanup: victim/caster death, leave, character removal end the folder + freeze/slow instances; False Image removed on caster death/leave.
- Client `StarterPlayer.StarterPlayerScripts.KuraiGenjutsuClient` (273 lines): Glare blur+reversed move, Puppet drift, Blackout dark, Melody tint, Hallucination ghosts, Mirage hide+offset ghost, Bind/Torment desaturate; non-Subtle white flash; safety stop at EndsAt+0.3 s. Key X, ignores gameProcessed.

## Deviations / notes
- Key X clash: grep shows X also in Handsign/Chakra training LocalScripts and equipped-tool scripts (Nagato paths, Steam Choke, Kagunes Mut2/3, Deidara C2). Client only fires X while you are in a genjutsu; not overridden. Owner may rebind (`BREAK_KEY`).
- Area + Melody: Area only gives its duration x0.7 (Melody keeps its own 15 radius around caster). Action values read from ClassData.Parts (ctx.value would add mod radius).
- Blackout vision circle, Mind's Eye marker, no cast sounds (CombatCore.Sounds has no Tap/ShockS; Melody sound tries char ShockS). False Image visible to all, not enemy-only.
- Drain heals per 0.5 s tick (Poof burst each time). NPC light victims get 20% slow only.
- Caster death ends their genjutsu (safety choice).
## Needs
- 2-client playtest per plan checklist; Edit-mode require cache stale.
