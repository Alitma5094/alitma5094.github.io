AUTHOR = 'Andrew Litman'
SITENAME = 'The Inbetween Place'
SITEURL = ""

PATH = "content"

THEME = "themes/report"
THEME_STATIC_DIR = "static"
USE_FOLDER_AS_CATEGORY = True

ARCHIVES_SAVE_AS = ""
AUTHOR_SAVE_AS = ""
AUTHORS_SAVE_AS = ""
CATEGORY_SAVE_AS = "{slug}.html"
CATEGORY_URL = "{slug}/"
CATEGORIES_SAVE_AS = ""
TAGS_SAVE_AS = ""

ARTICLE_URL = "{category}/{slug}/"
ARTICLE_SAVE_AS = "{category}/{slug}.html"

TIMEZONE = 'America/New_York'

DEFAULT_LANG = 'en'
DEFAULT_DATE = "fs"

FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

DEFAULT_PAGINATION = False

RELATIVE_URLS = True

STATIC_PATHS = ['images', 'extra/CNAME']
EXTRA_PATH_METADATA = {'extra/CNAME': {'path': 'CNAME'},}