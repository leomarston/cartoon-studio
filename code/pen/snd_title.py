"""snd_title.py: the title card. Eyes, a button, the lamp, everybody sits. Four notes. python3 snd_title.py"""
from snd_kit import *
import sys
N=60
b=Band('title',N);n=b.n
n('cb',8,14,'C2',96);n('cb',8,14,'C3',70)
n('cl',18,9,'G4',74);n('cl',19,8,'E4',40)
n('cel',28,14,'E6',82);n('cel',28,14,'C6',56)
n('tri',40,16,0,52);n('pz',40,6,'C3',66);n('pz',40,6,'G3',50);n('cel',40,12,'G6',40)
b.save()
