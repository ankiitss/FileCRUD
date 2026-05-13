#project - crud operation
from pathlib import Path
import os
def readfileandfolder():
        try:
            p = Path("")
            items = list(p.rglob('*'))
            for index, file in enumerate(items):
                print(f"{index + 1} - {file}")
        except Exception as e:
            print(e)
           

def create_file():
    readfileandfolder()
    try:
        
        file_name = input("enter  name of your file: ")
        p = Path(file_name)
        if p.exists():
            print('FILE ALREADY EXISTS')
        else:
            with open(file_name,'w')as file:
                content = input('enter your file content: ')
                file.write(content)
                print('FILE ADDED!')
    except Exception as e:
        print(e)

def read_file():
    readfileandfolder()
    file_name = input("enter name of your file: ")
    p =Path(file_name)
    if p.exists():
        with open(file_name,'r') as file:
            print(file.read())
    else:
        print('FILE NOT FOUND!')


def update_file():
    try:
        readfileandfolder()
        file_name = input("enter name of your file: ")
        p =Path(file_name)
        if p.exists():
            print("press 1 to overwrite the content")
            print("press 2 to append new content")

            option = int(input("enter your choice for updating a file: "))
            if option == 1:
                with open(file_name,'w')as file:
                    content = input('enter your contant: ')
                    file.write(content)
                    print('content changed..')

            elif option ==2:
                with open(file_name,'w')as file:
                    content = input('enter your contant: ')
                    file.write(content)
                    print('content changed..')
            else:
                print("INVALID INPUT")
        else:
            print("file does not existsi")

    except Exception as e:
        print(e)

def delete_file():
    try:
        readfileandfolder()
        file_name = input("enter name of your file: ")
        p = Path(file_name)
        if p.exists():
            os.remove(p)
            print("FILE DELETE")
        else:
            print("FILE DOES NOT EXIT!!")
    except Exception as e:
        print(e)

def rename_file():
    readfileandfolder()
    file_name =input("enter name of your file: ")
    p = Path(file_name)
    if p.exists():
        new_file = input('enter new name of your file: ')
        p.rename(new_file)
        print('FILE RENAMED')
    else:
        print('FILE NOT FOUND')

def create_folder():
    readfileandfolder()
    folder_name = input('enter name of your folder')
    p = Path(folder_name)
    if p.exists():
        print('FOLDER ALREADY EXISTS!')
    else:
        p.mkdir()
        print('FOLDER CREATED!')


def delete_folder():
    readfileandfolder()
    folder_name = input("enter name of your folder: ")
    p = Path(folder_name)
    if p.exists():
        p.rmdir()
        print('FOLDER DELETE')
    else:
        print('FOLDER DOS NOT EXISTS')

def create_file_in_folder():
    readfileandfolder()
    folder_name = input('enter a your folder name: ')
    file_name = input("enter your file name: ")
    p =Path(folder_name)
    p =Path(file_name)
    if p.exists():
        print('FILE ALRADY EXISTS')
    elif p.exists():
        p.parent.mkdir()
        print('CREATE A NEW FOLDER')
    else:
        print('file creat in folder')

 
    try:
        readfileandfolder()
        file_name = input("enter name of your file: ")
        p = Path(file_name)
        if p.exists():
            new_name = input("enter new name of your file: ")
            p.rename(new_name)
            print("FILE RENAMED")
        else:
            print("FILE DOES NOT EXIT!!")
    except Exception as e:
        print(e)





while True:
    print("press 1 for creating a file")
    print("press 2 for reading a file")
    print("press 3 for updating a file")
    print("press 4 for deleting a file")
    print("press 5 for renaming a file")
    print("press 6 for creating a folder")
    print("press 7 for deleting a folder")
    print("press 8 for file in folder")
    print("press 0 for exiting the program")

    option =int(input("enter your choice: "))
    if option ==1:
        create_file()

    elif option ==2:
        read_file()
    elif option ==3:
        update_file()
    elif option ==4:
        delete_file()
    elif option ==5:
        rename_file()
    elif option ==6:
        create_folder()
    elif option ==7:
        delete_folder()
    elif option ==8:
        create_file_in_folder()
    elif option ==0:
        break