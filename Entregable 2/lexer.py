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
    'HT_DECLARATION_OPEN',      # <health-topics
    'HT_DECLARATION_CLOSE',
    'HT_TOTAL',                 # total=
    'HT_DATE_GENERATED',
    #'HT_DATE_TIME',
    'HT_DATE',
    'HT_TIME',
    'DECLARATION_CLOSE',        # >

    # fourth line
    'HEALTH_TOPIC_OPEN',        # <health-topic
    'HEALTH_TOPIC_CLOSE',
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

    #19
    'GROUP_OPEN',
    'GROUP_CLOSE',

    # 21st line
    'LANGUAGE_MT_OPEN',
    'LANGUAGE_MT_CLOSE',

    # 22 - 24
    'MESH_HEADING_OPEN',
    'MESH_HEADING_CLOSE',
    'DESCRIPTOR_OPEN',
    'DESCRIPTOR_ID',
    'DESCRIPTOR_CLOSE',

    # 25
    'OTHER_LANGUAGE_OPEN',
    'OL_VERNACULAR_NAME',
    'OTHER_LANGUAGE_CLOSE',

    #26
    'PRIMARY_INSTITUTE_OPEN',
    'PRIMARY_INSTITUTE_CLOSE',

    #27
    'SEE_REFERENCE_OPEN',
    'SEE_REFERENCE_CLOSE',

    #28 
    
    'SITE_OPEN',
    'LANGUAGE_M_URL',
    
    #29
    'INFORMATION_CATEGORY_OPEN',
    'INFORMATION_CATEGORY_CLOSE',
    
    #30
    'ORGANIZATION_OPEN',
    'ORGANIZATION_CLOSE',

    #31
    'SITE_CLOSE',

    #39
    'STANDARD_DESCRIPTION_OPEN',
    'STANDARD_DESCRIPTION_CLOSE',

    #905
    'H1_OPEN',
    'H1_CLOSE',
    'H2_OPEN',
    'H2_CLOSE',
    'H3_OPEN',
    'H3_CLOSE',
    'H4_OPEN',
    'H4_CLOSE',

    #927
    'STRONG_OPEN',
    'STRONG_CLOSE',

    'RELATED_TOPIC_OPEN',
    'RELATED_TOPIC_CLOSE',

    'BR',

    'I_OPEN',
    'I_CLOSE',

    'QUALIFIER_OPEN',
    'QUALIFIER_CLOSE',

    'EM_OPEN',
    'EM_CLOSE',
    
    'B_OPEN',
    'B_CLOSE',

    'TABLE_OPEN',
    'TABLE_CLOSE',

    'THEAD_OPEN',
    'THEAD_CLOSE',
    
    'TR_OPEN',
    'TR_CLOSE',

    'TH_OPEN',
    'TH_CLOSE',

    'BORDER',
    'CLASS',
    'WIDTH',

    'TBODY_OPEN',
    'TBODY_CLOSE',

    'COLSPAN',

    'TD_OPEN',
    'TD_CLOSE',

    'TOPIC_OPEN',
    'LINKTEXT',
    'TOPIC_CLOSE',

    'COMMENT',
    'P_SLASH',

    'IMG',
    'SRC',
    'ALT',

    'CLOSING_DECLARATION',
    
    'PDOT_OPEN',
    'PDOT_CLOSE',

    'STYLE_OPEN',
    'STYLE_CLOSE',
    'STYLE',
    'SCOPE',
    'TYPE',


    'DATA',
    'TEXT',                     # Text content between tags
)

# Regular expression rules for tokens
def t_XML_DECLARATION_OPEN(t): 
    r'<\?xml'
    return t
def t_XML_DECLARATION_CLOSE(t):
    r'\?>'
    return t
def t_XML_VERSION(t):
    r'version='
    return t
def t_XML_VERSION_NUM(t):
    r'"[0-9]\.[0-9]"'
    return t
def t_XML_ENCODING(t):
    r'encoding='
    return t
def t_XML_ENCODER(t):
    r'\"(UTF-8|UTF-16|UTF-32|ASCII|ISO-8859-1|ISO-8859-15|Windows-1252|Shift[ -]JIS|EUC-JP|GB(?:2312|K|18030)|Big5|KOI8-R|MacRoman|Cp1251|ISO-2022|Base64)\"'
    return t

def t_DOCTYPE(t):
    r'<!DOCTYPE.*?>'
    return t

def t_HT_DECLARATION_OPEN(t):
    r'<health\-topics'
    return t
def t_HT_DECLARATION_CLOSE(t):
    r'</health-topics>'
    return t
def t_HT_TOTAL(t):
    r'total='
    return t
def t_HT_DATE_GENERATED(t):
    r'date\-generated='
    return t
def t_HT_DATE(t):
    r'"(0[1-9]|1[0-2])\/(0[1-9]|[12][0-9]|3[01])\/(19|20)\d{2}\s'
    return t
def t_HT_TIME(t):
    r'(0[0-9]|1[0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]"'
    return t
def t_DECLARATION_CLOSE(t):
    r'>'
    return t

def t_HEALTH_TOPIC_OPEN(t):
    r'<health-topic'
    return t

def t_HEALTH_TOPIC_CLOSE(t):
    r'</health-topic>'
    return t

def t_META_DESC(t):
    r'meta-desc='
    return t
def t_TITLE(t):
    r'title='
    return t
def t_URL(t):
    r'url='
    return t
def t_WEB_PAGES(t):
    r'\"http.*?\"'
    return t
def t_ID(t):
    r'(id=)|(ID=)'
    return t
def t_NUMBER(t):
    r'\"\d+\"'
    return t
def t_LANGUAGE(t):
    r'language='
    return t
def t_DATE_CREATED(t):
    r'date-created='
    return t
def t_DATE(t):
    r'\"(0[1-9]|1[0-2])\/(0[1-9]|[12][0-9]|3[01])\/(19|20)\d{2}\"'
    return t
def t_ALSO_CALLED_OPEN(t):
    r'<also-called>'
    return t
def t_ALSO_CALLED_CLOSE(t):
    r'</also-called>'
    return t

def t_FULL_SUMMARY_OPEN(t):
    r'<full-summary>'
    return t
def t_FULL_SUMMARY_CLOSE(t):
    r'</full-summary>'
    return t
def t_P_OPEN(t):
    r'<p>'
    return t
def t_A_OPEN(t):
    r'<a '
    return t
def t_HREF(t):
    r'href='
    return t
def t_A_CLOSE(t):
    r'</a>'
    return t
def t_P_CLOSE(t):
    r'</p>'
    return t

def t_UL_OPEN(t):
    r'<ul>'
    return t
def t_UL_CLOSE(t):
    r'</ul>'
    return t
def t_LI_OPEN(t):
    r'<li>'
    return t
def t_LI_CLOSE(t):
    r'</li>'
    return t
def t_P_CLASS(t):
    r'<p\sclass="">'
    return t

def t_DATA(t):
    r'"([^"]*)"'
    return t

def t_GROUP_OPEN(t):
    r'<group'
    return t
def t_GROUP_CLOSE(t):
    r'</group>'
    return t

def t_LANGUAGE_MT_OPEN(t):
    r'<language-mapped-topic'
    return t
def t_LANGUAGE_MT_CLOSE(t):
    r'</language-mapped-topic'
    return t

def t_MESH_HEADING_OPEN(t):
    r'<mesh-heading>'
    return t

def t_MESH_HEADING_CLOSE(t):
    r'</mesh-heading>'
    return t

def t_DESCRIPTOR_OPEN(t):
    r'<descriptor'
    return t

def t_DESCRIPTOR_ID(t):
    r'\"[A-Z]\d+\"'
    return t
    
def t_DESCRIPTOR_CLOSE(t):
    r'</descriptor>'
    return t

def t_OTHER_LANGUAGE_OPEN(t):
    r'<other-language'
    return t
def t_OL_VERNACULAR_NAME(t):
    r'vernacular-name='
    return t
def t_OTHER_LANGUAGE_CLOSE(t):
    r'</other-language>'
    return t

def t_PRIMARY_INSTITUTE_OPEN(t):
    r'<primary-institute'
    return t
def t_PRIMARY_INSTITUTE_CLOSE(t):
    r'</primary-institute>'
    return t

def t_SEE_REFERENCE_OPEN(t):
    r'<see-reference>'
    return t
def t_SEE_REFERENCE_CLOSE(t):
    r'</see-reference>'
    return t

def t_SITE_OPEN(t):
    r'<site'
    return t
def t_LANGUAGE_M_URL(t):
    r'language-mapped-url=' 
    return t

def t_INFORMATION_CATEGORY_OPEN(t):
    r'<information-category>'
    return t
def t_INFORMATION_CATEGORY_CLOSE(t):
    r'</information-category>'
    return t
    
def t_ORGANIZATION_OPEN(t):
    r'<organization>'
    return t
def t_ORGANIZATION_CLOSE(t):
    r'</organization>'
    return t

def t_STANDARD_DESCRIPTION_OPEN(t):
    r'<standard-description>'
    return t
def t_STANDARD_DESCRIPTION_CLOSE(t):
    r'</standard-description>'
    return t

def t_SITE_CLOSE(t):
    r'</site>'
    return t

def t_H1_OPEN(t):
    r'<h1>'
    return t

def t_H1_CLOSE(t):
    r'</h1>'
    return t

def t_H2_OPEN(t):
    r'<h2>'
    return t

def t_H2_CLOSE(t):
    r'</h2>'
    return t

def t_H3_OPEN(t):
    r'<h3>'
    return t
def t_H3_CLOSE(t):
    r'</h3>'
    return t

def t_H4_OPEN(t):
    r'<h4>'
    return t

def t_H4_CLOSE(t):
    r'</h4>'
    return t

def t_STRONG_OPEN(t):
    r'<strong>'
    return t
def t_STRONG_CLOSE(t):
    r'</strong>'
    return t

def t_RELATED_TOPIC_OPEN(t):
    r'<related-topic'
    return t
def t_RELATED_TOPIC_CLOSE(t):
    r'</related-topic>'
    return t

def t_BR(t):
    r'<br/>'
    return t

def t_I_OPEN(t):
    r'<i>'
    return t

def t_I_CLOSE(t):
    r'</i>'
    return t

def t_QUALIFIER_OPEN(t):
    r'<qualifier'
    return t

def t_QUALIFIER_CLOSE(t):
    r'</qualifier>'
    return t

def t_EM_OPEN(t):
    r'<em>'
    return t

def t_EM_CLOSE(t):
    r'</em>'
    return t

def t_B_OPEN(t):
    r'<b>'
    return t

def t_B_CLOSE(t):
    r'</b>'
    return t

def t_TABLE_OPEN(t):
    r'<table'
    return t

def t_TABLE_CLOSE(t):
    r'</table>'
    return t

def t_TR_OPEN(t):
    r'<tr'
    return t

def t_TR_CLOSE(t):
    r'</tr>'
    return t

def t_TH_OPEN(t):
    r'<th'
    return t

def t_TH_CLOSE(t):
    r'</th>'
    return t

def t_BORDER(t):
    r'border='
    return t

def t_CLASS(t):
    r'class='
    return t

def t_WIDTH(t):
    r'width='
    return t

def t_THEAD_OPEN(t):
    r'<thead>'
    return t

def t_THEAD_CLOSE(t):
    r'</thead>'
    return t

def t_TBODY_OPEN(t):
    r'<tbody>'
    return t

def t_TBODY_CLOSE(t):
    r'</tbody>'
    return t

def t_COLSPAN(t):
    r'colspan='
    return t
    
def t_TD_OPEN(t):
    r'<td>'
    return t

def t_TD_CLOSE(t):
    r'</td>'
    return t

def t_TOPIC_OPEN(t):
    r'(<topic)|(<TOPIC)'
    return t

def t_TOPIC_CLOSE(t):
    r'</topic>'
    return t

def t_LINKTEXT(t):
    r'(LINKTEXT=)|(linktext=)'
    return t

def t_COMMENT(t):
    r'<!.*\n?.*>'
    return t

def t_P_SLASH(t):
    r'<p\s/>'
    return t

def t_IMG(t):
    r'<img'
    return t

def t_SRC(t):
    r'src='
    return t

def t_ALT(t):
    r'alt='
    return t

def t_CLOSING_DECLARATION(t):
    r'/>'
    return t

def t_PDOT_OPEN(t):
    r'<p.'
    return t

def t_PDOT_CLOSE(t):
    r'</p.>'
    return t

def t_STYLE_OPEN(t):
    r'<style'
    return t

def t_STYLE_CLOSE(t):
    '</style>'
    return t
    
def t_SCOPE(t):
    'scope='
    return t

def t_STYLE(t):
    'style='
    return t

def t_TYPE(t):
    'type='
    return t

t_TEXT = r'[^<>\n]+'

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

    output_filename = '/home/erick/Desktop/Computabilidad/tareas-programadas-plexus/Entregable 2/test_OUT.xml'

    # Open the output file for writing
    # with open(output_filename, 'w') as out_file:
    #     # Tokenize
    #     while True:
    #         tok = lexer.token()
    #         if not tok: 
    #             break      # No more input
    #         # Write each token to the output file
    #         out_file.write(f"{tok}\n")

# Tokenize with filename
tokenize_file('/home/erick/Desktop/Computabilidad/tareas-programadas-plexus/Entregable 2/mplus_topics_2024-08-10(2).xml')
#tokenize_file('/home/erick/Desktop/Computabilidad/tareas-programadas-plexus/Entregable 2/test.xml')
