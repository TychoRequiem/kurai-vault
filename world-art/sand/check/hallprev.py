import sys;sys.path.insert(0,r'C:\Users\matvo\Documents\Claude Game\world-art\sand')
import sand
old=sand.hall
sand.SAND['hallroom']=lambda:(old(),sand.IN['hall'])[1]
sand.SAND['hs']=lambda:(sand.IN.clear(),old())[1]
if __name__=='__main__': sand.run()
