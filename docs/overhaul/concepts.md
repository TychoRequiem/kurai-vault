---
tags: [overhaul, ideas]
status: parked
updated: 2026-12-20
---
# Concepts

Ideas for later. Not scheduled.

## Remake the Chunin and Jounin exam places
- The exams currently teleport players to places the owner doesn't have: Chunin exam → 11990496473 (`ChuninExams` line 483), Jounin exam → 6498421918 (`JouninExams` line 483).
- The exam places need to be rebuilt as places in the Kurai universe (6275285043), and those two teleport ids switched to the new places.
- Until then, starting either exam sends players to a place that isn't ours.
- Related: `SpawnResolver.ShouldTeleport` (the Chunin Exams spawn rule) and the Jounin exam were never reviewed (see [[HANDOFF]] "Still to do").
