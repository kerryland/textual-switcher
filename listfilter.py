import unicodedata
from fuzzywuzzy import fuzz


def filter_printable(s):
    """Keep printable characters (including non-ASCII), drop control chars."""
    return ''.join(c for c in s if c.isprintable())


class ListFilter(object):
    def __init__(self):
        self._search_key = ""

    def update_search_key(self, search_key):
        self._search_key = self._normalize(search_key)

    def _normalize(self, title):
        if title is None:
            return ""
        if isinstance(title, bytes):
            title = title.decode('utf-8', 'ignore')
        elif not isinstance(title, str):
            title = str(title)
        title = unicodedata.normalize('NFKD', title)
        title = filter_printable(title)
        for c in [" ", "\n", "\t"]:
            title = title.replace(c, "")
        title = title.lower()
        return title

    def get_candidate_score(self, candidate):
        if not self._search_key:
            return 100
        candidate = self._normalize(candidate)
        if not candidate:
            return 0
        if candidate in self._search_key or self._search_key in candidate:
            return 100
        score = fuzz.ratio(self._search_key, candidate)
        return score
