import os

os.chdir('/Users/anikdas/MYSPACE/Messy')  #paste the path of the directory u wish to organize
types = []
if os.getcwd() == "/Users/anikdas/MYSPACE/Messy":
    print('We are in the correct Directory')
    for i in os.listdir():   #listing every object (file or directory) in the directory selected
        if i.startswith('.'): #ignoring hidden files
            continue
        else:
                if os.path.isfile(i):
                    ext = os.path.splitext(i)[1]  #extracting the extension of the files
                    if ext == '':
                        ext = 'no_extension'
                    if ext in types:
                        continue
                    else:
                        types.append(ext)
                        os.makedirs(ext.replace('.', ''), exist_ok = True) #creating the file only if the file with the same name doesnt exist (THINK)


print(f'We have the following file types:{types}')


















