import markdown
from functions.fileGetter import FileGetter
from functions.htmlMaker import FileMaker

fileMaker = FileMaker('output')

fileGetter = FileGetter('tempMD',fileMaker)
fileGetter.getFiles()