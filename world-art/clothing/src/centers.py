"""Prints the _Build table entries (limb, centre, atlas, slot) of every mesh and the back height for the symbol spots."""
import numpy as np, parts3d_a as A, parts3d_b as B, parts3d_d as C_, parts3d_e as E_
SL = dict(Vest='Chest', Belt='Waist', Boots='Feet', ArmGuard='Arms', ArmWrap='Arms', Headband='Head', ThighPouch='Thigh', Collar='Neck', Coat='Chest', Cloak='Chest', CoatTailR='Legs', CoatTailL='Legs', Scarf='Neck', Sash='Waist', ChestArmor='Chest', Mask='Face', HalfVest='Chest', Tunic='Chest', CropVest='Chest', LegWrap='Shins', SkirtR='Legs', SkirtL='Legs', ReedsR='Legs', ReedsL='Legs', FurCollar='Neck', HipCloth='Legs', ShoulderCloth='UpperArm', RobeKneeR='Legs', RobeKneeL='Legs', RobeLongR='Legs', RobeLongL='Legs', RobeHipR='Legs', RobeHipL='Legs', ApronR='Apron', ApronL='Apron', WideSleeve='Sleeves', TiedSleeve='Sleeves', LooseLeg='Trousers', Shorts='Trousers', StrawSandal='Feet', Shawl='Neck', HeadCloth='Head')
for bl, k in ((A.BUILD, 'a'), (B.BUILD_B, 'b'), (C_.BUILD_C, None), (E_.BUILD_E, 'c')):
    for n, f in bl.items():
        m = f(); c = m.center; lim = m.limb; a = k or C_.TEX_C.get(n, 'c'); print('%s={"%s",%.4g,%.4g,%.4g,"%s","%s"},' % (n, lim, *c, a, SL[n]))
        if SL[n] == 'Chest':
            g = m.V[(m.V[:, 1] > -.3) & (m.V[:, 1] < .75) & (np.abs(m.V[:, 0]) < .5)]; print('   -- back z max %.3f, front z min %.3f' % (g[:, 2].max(), g[:, 2].min()))
