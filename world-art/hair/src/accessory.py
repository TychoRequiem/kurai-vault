import os
S = dict(old_receding=(140702519726974, .0028,.0441,.1940, 1.6128,1.2020,1.2513), slick_back=(112076480536366, .0004,.2140,.0633, 1.6391,1.4496,1.5656), short_spiky=(114666619664364, -.0277,.3472,.0419, 1.7749,1.4560,1.8464),
 bob=(123832094652649, 0,.2052,.0740, 1.8827,1.5140,1.7468), shoulder_side=(90206188033250, 0,-.0950,.1838, 1.8675,2.1728,1.9637), twin_braids=(93208882886474, .0005,-.5356,.1877, 1.7762,2.8007,1.9393), curls=(123131705177973, -.0224,.3457,.1270, 1.9988,1.6101,1.8445),
 high_ponytail=(71875274843110, .0001,.1198,.3480, 1.5228,2.0854,2.2860), low_ponytail=(75632602382195, 0,-.3489,.2675, 1.5629,2.5293,2.0146), undercut=(74993668544304, -.0802,.4263,-.0154, 1.4805,1.3317,1.5811), long_fringe=(76377766482591, -.0052,-.4687,.1923, 1.7072,2.8658,2.0082),
 locs_tied=(127734546645650, -.0058,-.3030,.3197, 1.6130,2.3991,1.9205), old_topknot=(129363934163022, -.0012,.2933,.1602, 1.4994,1.7047,1.1741), long_loose=(98513065272946, -.0097,-.5172,.3101, 1.8252,3.0117,1.7884))
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'models', 'acc')
cf = lambda n, p, r=(1,0,0,0,1,0,0,0,1): '<CoordinateFrame name="%s">' % n + ''.join('<%s>%.5f</%s>' % (a, b, a) for a, b in zip(('X','Y','Z','R00','R01','R02','R10','R11','R12','R20','R21','R22'), tuple(p) + tuple(r))) + '</CoordinateFrame>'
v3 = lambda n, p: '<Vector3 name="%s"><X>%g</X><Y>%g</Y><Z>%g</Z></Vector3>' % ((n,) + tuple(p))
for k, (mid, x, y, z, a, b, c) in S.items():
    # the mesh came in turned half round: attachment = inverse(centre, turned) * (0, 0.6, 0)
    att = cf('CFrame', (x, .6 - y, z), (-1,0,0,0,1,0,0,0,-1))
    name = 'Hair' + ''.join(w.title() for w in k.split('_'))
    open(os.path.join(D, k + '.rbxmx'), 'w').write('<roblox version="4"><Item class="Accessory" referent="A"><Properties><string name="Name">%s</string></Properties><Item class="Part" referent="B"><Properties><string name="Name">Handle</string><bool name="Anchored">false</bool><bool name="CanCollide">false</bool><bool name="CanTouch">false</bool><bool name="CanQuery">false</bool><bool name="CastShadow">false</bool><bool name="Massless">true</bool><token name="TopSurface">0</token><token name="BottomSurface">0</token><token name="shape">1</token>%s</Properties><Item class="SpecialMesh" referent="C"><Properties><string name="Name">Mesh</string><Content name="MeshId"><url>rbxassetid://%d</url></Content><Content name="TextureId"><url>rbxassetid://72214429751020</url></Content><token name="MeshType">5</token>%s</Properties></Item><Item class="Attachment" referent="D"><Properties><string name="Name">HairAttachment</string>%s</Properties></Item></Item></Item></roblox>' % (name, v3('size', (a, b, c)), mid, v3('Scale', (1, 1, 1)), att))
print(len(S))
