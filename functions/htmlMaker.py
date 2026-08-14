import io
import os
import re
from bs4 import BeautifulSoup, Tag
from PIL import Image
from typing import TextIO

import markdown
from markdown import postprocessors

from functions import deWikifier

class FileMaker:
    def __init__(self, outputPath):
        """
        :param outputPath: the Path in which this object will create files and directories
        """
        self.outputPath = outputPath
        self.deWikifier = deWikifier.DeWikifier()

    def makeDir(self, root):
        """
        :param root: directory in which to create the new directory
        :return: nothing, creates a new directory
        """
        os.mkdir(self.outputPath+os.sep+root)

    def makeFile(self,root,file):
        """
        :param root: directory of the file
        :param file: name of the file
        writes files in the selected output path
        """

        md_configs = {
            'mdx_wikilink_plus': {
                'end_url': '.html',
                'url_case': 'lowercase',
                #'html_class': 'a-custom-class',
                #read more at https://pypi.org/project/mdx-wikilink-plus/#:~:text=An%20example%20with%20configuration
            },
        }

        fileName = file.replace(".md", ".html")
        with open(self.outputPath + os.sep + fileName, mode="w+") as targetFile:
            #TODO : add filename as header : targetFile.write(file), check beatifulsoup https://pypi.org/project/beautifulsoup4/
            with open(root + os.sep + file, mode="r") as sourceFile:
                sourceFile = self.embedMDtoIframe(sourceFile)
                htmlTranslation = markdown.markdown(sourceFile, extensions=["mdx_wikilink_plus", "tables", "nl2br"], extension_configs=md_configs)
                htmlTranslation = self.deWikifier.removeChevron(htmlTranslation)
            targetFile.write(htmlTranslation)

    def makeImg(self, root, file):
        '''
        :param root: directory of the file
        :param file: name of the file
        formats image names and copies them into the output folder
        '''
        with Image.open(root + os.sep + file) as sourceFile:
            file = re.sub(r"\s", r"-", file)
            file = file.casefold()

            sourceFile.save(self.outputPath + os.sep + file, sourceFile.format)

    def embedMDtoIframe(self, sourceFile : TextIO)->str:
        '''
        removes md Embeds and subsitutes them with iframes
        :param sourceFile: file that will be read and processed
        :return: the processed string with pre-made iframe tags
        '''
        pattern=re.compile(r"!\[{2}([\w\s]+)\]{2}")
        inputFile = sourceFile.read()

        return re.sub(pattern, r'<iframe id="\1" src="\1.html"></iframe>', inputFile)