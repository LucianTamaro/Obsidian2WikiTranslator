import os
import shutil

from functions.htmlMaker import FileMaker


class FileGetter:
    def __init__(self, inputPath, fileMaker):
        """
        :param inputPath: the path from which to get the files
        :param fileMaker: the FileMaker object used to create the files and directories
        """
        self.inputPath = inputPath
        self.fileMaker = fileMaker

    def getFiles(self):
        """
        this method will find files in the input path and export them through the FileMaker object
        """
        for root, dirs, files in os.walk(self.inputPath):
            #self.fileMaker.makeDir(root)
            for file in files:
                if file.endswith(".md"):
                    self.fileMaker.makeFile(root, file)
                if file.endswith(".png") or file.endswith(".jpg"):
                    self.fileMaker.makeImg(root, file)
