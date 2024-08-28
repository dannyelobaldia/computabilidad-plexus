# ------------------------------------------------------------
 # lexer.py
 #
 # tokenizer for xml tags
 # ------------------------------------------------------------
import ply.lex as lex

# List of token names
tokens = (
    'XML_DECLARATION',  # <?xml ... ?>
    'DOCTYPE',          # <!DOCTYPE ... >
    'TAG_OPEN',         # <tagname>
    'TAG_CLOSE',        # </tagname>
    'SELF_CLOSING_TAG', # <tagname />
    'ATTRIBUTE_NAME',   # attributeName
    'ATTRIBUTE_VALUE',  # "attributeValue"
    'TEXT',             # Text content between tags
)

# Regular expression rules for tokens
t_XML_DECLARATION = r'<\?xml.*?\?>'
t_DOCTYPE = r'<!DOCTYPE.*?>'
t_TAG_OPEN = r'<[a-zA-Z_:][a-zA-Z0-9._:-]*>'
t_TAG_CLOSE = r'</[a-zA-Z_:][a-zA-Z0-9._:-]*>'
t_SELF_CLOSING_TAG = r'<[a-zA-Z_:][a-zA-Z0-9._:-]*/>'
t_ATTRIBUTE_NAME = r'[a-zA-Z_:][a-zA-Z0-9._:-]*'
t_ATTRIBUTE_VALUE = r'\"[^\"]*\"'

# Define a rule so we can track line numbers
def t_newline(t):
     r'\n+'
     t.lexer.lineno += len(t.value)

# Handling text content between tags
def t_TEXT(t):
    r'[^<]+'
    return t

# A string containing ignored characters (spaces and tabs)
t_ignore  = ' \t'

# Error handling rule
def t_error(t):
     print("Illegal character '%s'" % t.value[0])
     t.lexer.skip(1)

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
tokenize_file('test.xml')
