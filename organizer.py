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
            if os.path.isdir(i):
                what = 'directory'
                ext = "NA"
            elif os.path.isfile(i):
                what = 'file'
                ext = os.path.splitext(i)[1]
            else:
                what = 'neither a directory or a file'
            print(f"{i} -> {what} -> {ext}")














