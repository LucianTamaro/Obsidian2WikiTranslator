import os
import markdown

from functions import deWikifier

class FileMaker:
    def __init__(self, outputPath):
        '''
        :param outputPath: the Path in which this object will create files and directories
        '''
        self.outputPath = outputPath
        self.deWikifier = deWikifier.DeWikifier()

    def makeDir(self, root):
        '''
        :param root: directory in which to create the new directory
        :return: nothing, creates a new directory
        '''
        os.mkdir(self.outputPath+os.sep+root)

    def makeFile(self,root,file):
        '''
        :param root: directory of file
        :param file: file name
        :return: nothing, writes files in the selected output Path
        '''
        fileName = file.replace(".md", ".html")
        '''currentFile = open(self.outputPath + os.sep + root + os.sep + fileName, mode="w")'''
        currentFile = open(self.outputPath + os.sep + fileName, mode="w")
        currentFile.write(file)
        baseFile = open(root + os.sep + file, mode="r")
        htmlTranslation = markdown.markdown(baseFile.read())
        htmlTranslation = self.deWikifier.removeWL(htmlTranslation)

        currentFile.write(htmlTranslation)
        currentFile.close()
        baseFile.close()