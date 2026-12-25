import json,sys
for t in sys.argv[1:]:
    I=json.load(open(r'C:\Users\matvo\Documents\Claude Game\world-art\accessories\models\%s.json'%t))
    print('{'+','.join('%s={"%s",%.4f,%.4f,%.4f,%.3f}'%(n,v['limb'],*v['center'],v['size'][1]) for n,v in I.items())+'}')
