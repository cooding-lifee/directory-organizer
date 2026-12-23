import os
from pathlib import Path

os.chdir('/Users/anikdas/MYSPACE/Messy')  #paste the path of the directory u wish to organize
types = []
if os.getcwd() == "/Users/anikdas/MYSPACE/Messy":
    print('We are in the correct Directory')
    for i in os.listdir():
        if i.startswith('.'):
            continue
        else:
            if os.path.isfile(i):
                ext = os.path.splitext(i)[1]
                if ext == '':
                    ext = 'no_extension'
                if ext in types:
                    continue
                else:
                    types.append(ext)

print(types)


















