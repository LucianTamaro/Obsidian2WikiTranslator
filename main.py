import markdown
from functions.fileGetter import FileGetter
from functions.htmlMaker import FileMaker

'''
with open("tempMD/A.md") as input_file:
    text = input_file.read()
html = markdown.markdown(text)
outputFile.write(html)
'''
fileMaker = FileMaker('output')

fileGetter = FileGetter('tempMD',fileMaker)
fileGetter.getFiles()