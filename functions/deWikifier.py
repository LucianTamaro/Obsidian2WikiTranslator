import re
from contextlib import nullcontext

class DeWikifier:
    def __init__(self):
        self.pattern = re.compile(r"\^[a-zA-Z0-9]{6}")

    def removeChevron(self, text):
        """
        :param text: text to edit
        :return: text with Wiki Links turned into simple <a> html tags
        """
        text = re.sub(self.pattern, "", text)

        return text