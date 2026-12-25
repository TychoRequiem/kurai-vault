# JutsuFX v3
ReplicatedStorage.Kurai.JutsuFX client play(element, form, phase, data) returns cancellable Folder.
Fire/Wind/Lightning/Earth/Water 1..5. Ball/Stream/Wall 1/2/5.
charge origin .2s, projectile/stream origin target duration, impact position optional ground and origin for Earth.
wall origin ground direction width height duration. Armour and vacuum dome sample caster origin once.
PICKS rows show selected Intelfy frames. pack.py all repacks eight 512px Grid4x4 sheets from v2 and v1.
Wind and smoke use original v2 1024px Grid8x8. IDs and callback results in vfx-textures/ASSET-IDS.md.
One preload at client require. Pending or failed textures use local smoke until ready on subsequent emits.
Ball 1+2+5 emitters, Stream 3+5, Wall up to 4+4 including one impact. Estimated peak under 100 particles.
One Earth ground sample per play call. Debris cleanup, no frame listeners.
Edit compile, source equality, layout assignment and preload passed. Visual timing and counts await Claude capture.
