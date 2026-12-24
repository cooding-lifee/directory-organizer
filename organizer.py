import os
import shutil
dir_path = '/Users/anikdas/MYSPACE/Messy' #paste the path of the directory u wish to organize
os.chdir(dir_path)
types = []
if os.getcwd() == dir_path:

    print('We are in the correct Directory')
    for i in os.listdir():   #listing every object (file or directory) in the directory selected
        if i.startswith('.'): #ignoring hidden files
            continue
        else:
                if os.path.isfile(i):
                    ext = os.path.splitext(i)[1]  #extracting the extension of the files
                    source_path =os.path.join(dir_path, i)  #creating the path of the file with its extension
                    if ext == '':
                        ext = 'no_extension'
                    if ext in types:  # this extension has occured before
                        pass
                    else: #this extension hasn't occured before
                        types.append(ext)
                        os.makedirs(ext.replace('.', ''), exist_ok = True) #creating the file only if the file with the same name doesnt exist (THINK)

                    dest_path = os.path.join(dir_path, ext.replace('.', '')) #creating the path to which this file will be moved
                    shutil.move(source_path, dest_path)  #moving the file in source_path to the directory of its extension



print(f'We have the following file types:{types}')





















