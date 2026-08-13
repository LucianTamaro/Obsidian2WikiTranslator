import re
from contextlib import nullcontext


class DeWikifier:
    def removeWL(self, text):
        '''
        :param text: text to edit
        :return: text with Wiki Links turned into simple <a> html tags
        '''
        text = re.sub(r'\[\[', '<a href="', text)
        text = re.sub(r'\|', '.html">', text)
        text = re.sub(r'\]\]', '</a>', text)
        return text