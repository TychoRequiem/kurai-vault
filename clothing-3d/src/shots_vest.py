from looks import *
c=lambda x,r:dict(pieces=['vest_leaf','shoulder_pad','patch_leaf'],shift=dict(patch_leaf=[0,.055,.02]),pal=PAL['leaf'],pos=[x,0,0],rotz=r,hair='hair_a',haircol=(.17,.13,.12),pose=stand(5))
json.dump(dict(spp=64,shots=[dict(out='v_leaf.jpg',res=[2200,1000],cam=[0,-30,4.4],focus=[0,0,2.75],lens=70,spread=1.4,chars=[c(-4.9,-14),c(0,-88),c(4.9,194)])]),open(D+'/shots_vest.json','w'))
