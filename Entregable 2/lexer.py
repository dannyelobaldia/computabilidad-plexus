# ------------------------------------------------------------
 # lexer.py
 #
 # tokenizer for xml tags
 # ------------------------------------------------------------
import ply.lex as lex

# List of token names
tokens = (
    # first line
    'XML_DECLARATION_OPEN',     # <?xml ?>
    'XML_DECLARATION_CLOSE',    # ?>
    'XML_VERSION',              # version=
    'XML_VERSION_NUM',          # "#.#"
    'XML_ENCODING',             # encoding=
    'XML_ENCODER',               # ".*"

    # second line
    'DOCTYPE',                  # <!DOCTYPE ... >
    
    # third line
    'HT_DECLARATION_OPEN',      # <healt-topics
    'HT_TOTAL',                 # total=
    'HT_DATE_GENERATED',
    #'HT_DATE_TIME',
    'HT_DATE',
    'HT_TIME',
    'DECLARATION_CLOSE',        # >

    # fourth line
    'HEALTH_TOPIC_OPEN',        # <health-topic
    'META_DESC',                # meta-desc=
    'TITLE',                    # title=
    'URL',                      # url=
    'WEB_PAGES',                # "http.*"
    'ID',                       # id=
    'NUMBER',                   # \d+
    'LANGUAGE',                 # language=
    'DATE_CREATED',             # date-created=
    'DATE',                     # \"(0[1-9]|1[0-2])\/(0[1-9]|[12][0-9]|3[01])\/(19|20)\d{2}\"

    # fifth line
    'ALSO_CALLED_OPEN',         # <also-called>
    'ALSO_CALLED_CLOSE',        # <\also-called>

    # eighth line
    'FULL_SUMMARY_OPEN',
    'FULL_SUMMARY_CLOSE',
    'P_OPEN',
    'A_OPEN',                    #<a href=
    'HREF',
    'A_CLOSE',
    'P_CLOSE',

    'UL_OPEN',
    'UL_CLOSE',
    'LI_OPEN',
    'LI_CLOSE',
    'P_CLASS',

    'DATA',
    'TEXT',                     # Text content between tags
)

# Regular expression rules for tokens
t_XML_DECLARATION_OPEN = r'<\?xml'
t_XML_DECLARATION_CLOSE = r'\?>'
t_XML_VERSION = r'version='
t_XML_VERSION_NUM = r'"[0-9]\.[0-9]"'
t_XML_ENCODING = r'encoding='
t_XML_ENCODER = r'\"(UTF-8|UTF-16|UTF-32|ASCII|ISO-8859-1|ISO-8859-15|Windows-1252|Shift[ -]JIS|EUC-JP|GB(?:2312|K|18030)|Big5|KOI8-R|MacRoman|Cp1251|ISO-2022|Base64)\"'

t_DOCTYPE = r'<!DOCTYPE.*?>'

t_HT_DECLARATION_OPEN = r'<health\-topics'
t_HT_TOTAL = r'total='
t_HT_DATE_GENERATED = r'date\-generated='
t_HT_DATE = r'"(0[1-9]|1[0-2])\/(0[1-9]|[12][0-9]|3[01])\/(19|20)\d{2}'
t_HT_TIME = r' (0[0-9]|1[0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]"'
t_DECLARATION_CLOSE = r'>'

t_HEALTH_TOPIC_OPEN = r'<health-topic'
t_META_DESC = r'meta-desc='
t_TITLE = r'title='
t_URL = r'url='
t_WEB_PAGES = r'\"http.*?\"'
t_ID = r'id='
t_NUMBER = r'\"\d+\"'
t_LANGUAGE = r'language='
t_DATE_CREATED = r'date-created='
t_DATE =  r'\"(0[1-9]|1[0-2])\/(0[1-9]|[12][0-9]|3[01])\/(19|20)\d{2}\"'
t_ALSO_CALLED_OPEN = r'<also-called>'
t_ALSO_CALLED_CLOSE = r'</also-called>'

t_FULL_SUMMARY_OPEN = r'<full-summary>'
t_FULL_SUMMARY_CLOSE = r'</full-summary>'
t_P_OPEN = r'<p>'
t_A_OPEN = r'<a '
t_HREF = r'href='
t_A_CLOSE = r'</a>'
t_P_CLOSE = r'</p>'

t_UL_OPEN = r'<ul>'
t_UL_CLOSE = r'</ul>'
t_LI_OPEN = r'<li>'
t_LI_CLOSE = r'</li>'
t_P_CLASS = r'<p\sclass="">'

t_DATA = r'"([^"]*)"'

t_TEXT = r'[A-Za-z, \.][^<]*'

# Define a rule so we can track line numbers
def t_newline(t):
     r'\n+'
     t.lexer.lineno += len(t.value)

# A string containing ignored characters (spaces and tabs)
t_ignore  = ' \t'

# Error handling rule
def t_error(t):
     print("Illegal character '%s'" % t.value[0])
     t.lexer.skip(1)

# Handling text content between tags
# def t_TEXT(t):
#     r'.+([^<]*)'
#     return t

# Build the lexer
lexer = lex.lex()

# Function to read data from a file and tokenize it
def tokenize_file(filename):
    # Open the file
    with open(filename, 'r') as file:
        data = file.read()
    
    # Give data to lexer
    lexer.input(data)
    
    # Tokenize
    while True:
        tok = lexer.token()
        if not tok: 
            break      # No more input
        print(tok)

# Tokenize with filename
#tokenize_file('mplus_topics_2024-08-10(2).xml')
tokenize_file('/home/erick/Desktop/Computabilidad/tareas-programadas-plexus/Entregable 2/test.xml')
