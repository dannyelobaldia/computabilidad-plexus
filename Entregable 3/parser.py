# Copyright Dannyel Obaldia <dannyel.obaldia@ucr.ac.cr> & Erick Sibaja <erick.sibaja@ucr.ac.cr>

# ------------------------------------------------------------
 # lexer.py
 #
 # tokenizer for xml tags
 # ------------------------------------------------------------
import ply.lex as lex
import ply.yacc as yacc

# List of token names
tokens = (
    'XML_DECLARATION_OPEN',
    'XML_DECLARATION_CLOSE',
    'XML_VERSION',
    'XML_VERSION_NUM',
    'XML_ENCODING',
    'XML_ENCODER',
    'DOCTYPE',
    'HT_DECLARATION_OPEN',
    'HT_DECLARATION_CLOSE',
    'HT_TOTAL',
    'HT_DATE_GENERATED',
    'HT_DATE',
    'HT_TIME',
    'DECLARATION_CLOSE',
    'HEALTH_TOPIC_OPEN',
    'HEALTH_TOPIC_CLOSE',
    'META_DESC',
    'TITLE',
    'URL',
    'WEB_PAGES',
    'ID',
    'NUMBER',
    'LANGUAGE',
    'DATE_CREATED',
    'DATE',
    'ALSO_CALLED_OPEN',
    'ALSO_CALLED_CLOSE',
    'FULL_SUMMARY_OPEN',
    'FULL_SUMMARY_CLOSE',
    'FULL_SUMMARY',
    'GROUP_OPEN',
    'GROUP_CLOSE',
    'LANGUAGE_MT_OPEN',
    'LANGUAGE_MT_CLOSE',
    'MESH_HEADING_OPEN',
    'MESH_HEADING_CLOSE',
    'DESCRIPTOR_OPEN',
    'DESCRIPTOR_ID',
    'DESCRIPTOR_CLOSE',
    'OTHER_LANGUAGE_OPEN',
    'OL_VERNACULAR_NAME',
    'OTHER_LANGUAGE_CLOSE',
    'PRIMARY_INSTITUTE_OPEN',
    'PRIMARY_INSTITUTE_CLOSE',
    'SEE_REFERENCE_OPEN',
    'SEE_REFERENCE_CLOSE',
    'SITE_OPEN',
    'LANGUAGE_M_URL',
    'INFORMATION_CATEGORY_OPEN',
    'INFORMATION_CATEGORY_CLOSE',
    'ORGANIZATION_OPEN',
    'ORGANIZATION_CLOSE',
    'SITE_CLOSE',
    'STANDARD_DESCRIPTION_OPEN',
    'STANDARD_DESCRIPTION_CLOSE',
    'RELATED_TOPIC_OPEN',
    'RELATED_TOPIC_CLOSE',
    'QUALIFIER_OPEN',
    'QUALIFIER_ID',
    'QUALIFIER_CLOSE',
    'CLOSING_DECLARATION',
    'DATA',
    'TEXT',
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
    r'\"https?:\S+\"'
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

def t_FULL_SUMMARY(t):
    r'(?<=<full-summary>)(.|\n)*?(?=</full-summary>)'
    return t

def t_DESCRIPTOR_ID(t):
    r'"D[0-9]{6}"'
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
    r'</language-mapped-topic>'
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

def t_RELATED_TOPIC_OPEN(t):
    r'<related-topic'
    return t

def t_RELATED_TOPIC_CLOSE(t):
    r'</related-topic>'
    return t

def t_QUALIFIER_OPEN(t):
    r'<qualifier'
    return t

def t_QUALIFIER_ID(t):
    r'"Q[0-9]{6}"'
    return t

def t_QUALIFIER_CLOSE(t):
    r'</qualifier>'
    return t

def t_CLOSING_DECLARATION(t):
    r'/>'
    return t

def t_DATA(t):
    r'"([^"]*)"'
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

# Build the lexer
lexer = lex.lex()

# def p_test(t):
#     '''test : HEALTH_TOPIC_OPEN Meta_desc Also_called Full_summary Groups Language_map_topic Primary_institute Related_topics See_reference'''# Sites HEALTH_TOPIC_CLOSE'''
#     t[0] = ('Organization', t[1])

# def p_test(t):
#     '''test : Sites'''
#     t[0] = ('Organization', t[1])


# Define the parser with yacc

# Start symbol
def p_Valid_xml(t):
    '''Valid_xml : Header Body'''
    t[0] = ('Valid_xml', t[1], t[2])

# Header section
def p_Header(t):
    '''Header : XML_DECLARATION_OPEN XML_VERSION Version XML_ENCODING Encoder XML_DECLARATION_CLOSE DOCTYPE'''
    t[0] = ('Header', t[1], t[2], t[3], t[4], t[5], t[6], t[7])

def p_Version(t):
    '''Version : XML_VERSION_NUM'''
    t[0] = t[1]

def p_Encoder(t):
    '''Encoder : XML_ENCODER'''
    t[0] = t[1]

# Body section
def p_Body(t):
    '''Body : HT_DECLARATION_OPEN HT_TOTAL NUMBER HT_DATE_GENERATED HT_DATE HT_TIME DECLARATION_CLOSE Health_topics HT_DECLARATION_CLOSE'''
    t[0] = ('Body', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8])

def p_Health_topics(t):
    '''Health_topics : Health_topic
                     | Health_topic Health_topics'''
    if len(t) == 2:
        t[0] = ('Health_topics', t[1])
    else:
        t[0] = ('Health_topics', t[1], t[2])

def p_Health_topic(t):
    '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Also_called Full_summary Post_summary_tags HEALTH_TOPIC_CLOSE'''
    t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6])

# def p_Health_topic(t):
#     '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Also_called Full_summary Groups Language_map_topic Mesh_heading Other_language Primary_institute See_reference Sites HEALTH_TOPIC_CLOSE'''
#     t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11], t[12])    

# def p_Health_topic2(t):
#      '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Also_called Full_summary Groups Language_map_topic Mesh_heading Other_language Primary_institute See_reference Sites Related_topics HEALTH_TOPIC_CLOSE'''
#      t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11], t[12])

# def p_Health_topic3(t):
#     '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Also_called Full_summary Groups Language_map_topic Mesh_heading Other_language See_reference Sites HEALTH_TOPIC_CLOSE'''
#     t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11])

# def p_Health_topic4(t):
#     '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Also_called Full_summary Groups Language_map_topic Mesh_heading Other_language See_reference Sites Related_topics HEALTH_TOPIC_CLOSE'''
#     t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11], t[12])

# def p_Health_topic5(t):
#     '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Also_called Full_summary Groups Language_map_topic Mesh_heading Other_language Related_topics See_reference Sites HEALTH_TOPIC_CLOSE'''
#     t[0] = ('Organization', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11])

# def p_Health_topic6(t):
#     '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Also_called Full_summary Groups Language_map_topic Mesh_heading Other_language Sites HEALTH_TOPIC_CLOSE'''
#     t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10])

# def p_Health_topic7(t):
#     '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Also_called Full_summary Groups Language_map_topic Sites HEALTH_TOPIC_CLOSE'''
#     t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8])

# def p_Health_topic8(t):
#      '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Full_summary Groups Language_map_topic Primary_institute Related_topics Sites HEALTH_TOPIC_CLOSE'''
#      t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9])

# def p_Health_topic9(t):
#      '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Also_called Full_summary Groups Language_map_topic Primary_institute Related_topics See_reference Sites HEALTH_TOPIC_CLOSE'''
#      t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11])

# def p_Health_topic10(t):
#      '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Full_summary Groups Language_map_topic Mesh_heading Other_language Primary_institute Related_topics Sites HEALTH_TOPIC_CLOSE'''
#      t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11])

# def p_Health_topic11(t):
#     '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Also_called Full_summary Groups Language_map_topic Related_topics See_reference Sites HEALTH_TOPIC_CLOSE'''
#     t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10])

# def p_Health_topic12(t):
#      '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Also_called Full_summary Groups Language_map_topic Primary_institute  Sites HEALTH_TOPIC_CLOSE'''
#      t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9])

# def p_Health_topic13(t):
#      '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Also_called Full_summary Groups Language_map_topic Primary_institute Related_topics Sites HEALTH_TOPIC_CLOSE'''
#      t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10])

# def p_Health_topic14(t):
#      '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Also_called Full_summary Groups Language_map_topic Mesh_heading Other_language Primary_institute Related_topics See_reference Sites HEALTH_TOPIC_CLOSE'''
#      t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11], t[12])

# def p_Health_topic15(t):
#      '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Full_summary Groups Language_map_topic Mesh_heading Other_language Primary_institute Sites HEALTH_TOPIC_CLOSE'''
#      t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10])

# def p_Health_topic16(t):
#      '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Full_summary Groups Language_map_topic Primary_institute Sites HEALTH_TOPIC_CLOSE'''
#      t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8])

# def p_Health_topic17(t):
#      '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Full_summary Groups Language_map_topic Mesh_heading Other_language Primary_institute Related_topics See_reference Sites HEALTH_TOPIC_CLOSE'''
#      t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11], t[12])

# def p_Health_topic18(t):
#      '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Also_called Full_summary Groups Language_map_topic Other_language Primary_institute Sites HEALTH_TOPIC_CLOSE'''
#      t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10])

# def p_Health_topic19(t):
#      '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Also_called Full_summary Groups Language_map_topic Related_topics Sites HEALTH_TOPIC_CLOSE'''
#      t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11])

# Meta_desc section
def p_Meta_desc(t):
    '''Meta_desc : META_DESC DATA TITLE DATA URL WEB_PAGES ID NUMBER LANGUAGE DATA DATE_CREATED DATE DECLARATION_CLOSE'''
    t[0] = ('Meta_desc', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10])

# Also_called section
def p_Also_called(t):
    '''Also_called : ALSO_CALLED_OPEN TEXT ALSO_CALLED_CLOSE
                   | ALSO_CALLED_OPEN TEXT ALSO_CALLED_CLOSE Also_called'''
    if len(t) == 4:
        t[0] = ('Also_called', t[1], t[2], t[3])
    else:
        t[0] = ('Also_called', t[1], t[2], t[3], t[4])

# Full_summary section
def p_Full_summary(t):
    '''Full_summary : FULL_SUMMARY_OPEN FULL_SUMMARY FULL_SUMMARY_CLOSE'''
    t[0] = ('Full_summary', t[1], t[2], t[3])

def p_Post_summary_tags(t):
    '''Post_summary_tags : Tag Tag Tag Tag Tag Tag Tag Tag'''
    t[0] = ('Post_summary_tags', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8])

def p_Tag(t):
    '''Tag : Groups
    | Language_map_topic
    | Mesh_heading
    | Other_language
    | Primary_institute
    | See_reference
    | Sites
    | Related_topics
    | Empty'''
    t[0] = ('Post_summary_tags', t[1])

# Groups section
def p_Groups(t):
    '''Groups : Group
              | Group Groups'''
    if len(t) == 2:
        t[0] = ('Groups', t[1])
    else:
        t[0] = ('Groups', t[1], t[2])

def p_Group(t):
    '''Group : GROUP_OPEN URL WEB_PAGES ID NUMBER DECLARATION_CLOSE TEXT GROUP_CLOSE'''
    t[0] = ('Group', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8])

# Language_map_topic section
def p_Language_map_topic(t):
    '''Language_map_topic : Language_mt
                          | Language_mt Language_map_topic'''
    if len(t) == 2:
        t[0] = ('Language_map_topic', t[1])
    else:
        t[0] = ('Language_map_topic', t[1], t[2])

def p_Language_mt(t):
    '''Language_mt : LANGUAGE_MT_OPEN URL WEB_PAGES ID NUMBER LANGUAGE DATA DECLARATION_CLOSE TEXT LANGUAGE_MT_CLOSE'''
    t[0] = ('Language_mt', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10])

# Mesh_heading section
def p_Mesh_heading(t):
    '''Mesh_heading : MESH_HEADING_OPEN Descriptor MESH_HEADING_CLOSE
                    | MESH_HEADING_OPEN Descriptor MESH_HEADING_CLOSE Mesh_heading
                    | MESH_HEADING_OPEN Descriptor Qualifier MESH_HEADING_CLOSE
                    | MESH_HEADING_OPEN Descriptor Qualifier MESH_HEADING_CLOSE Mesh_heading'''
    if len(t) == 4:
        t[0] = ('Mesh_heading', t[1], t[2], t[3])
    elif len(t) == 5:
        t[0] = ('Mesh_heading', t[1], t[2], t[3], t[4])
    else:
        t[0] = ('Mesh_heading', t[1], t[2], t[3], t[4], t[5])

def p_Descriptor(t):
    '''Descriptor : DESCRIPTOR_OPEN ID DESCRIPTOR_ID DECLARATION_CLOSE TEXT DESCRIPTOR_CLOSE'''
    t[0] = ('Descriptor', t[1], t[2], t[3], t[4], t[5], t[6])

# Other_language section
def p_Other_language(t):
    '''Other_language : OTHER_LANGUAGE_OPEN OL_VERNACULAR_NAME DATA URL WEB_PAGES DECLARATION_CLOSE TEXT OTHER_LANGUAGE_CLOSE
                      | OTHER_LANGUAGE_OPEN OL_VERNACULAR_NAME DATA URL WEB_PAGES DECLARATION_CLOSE TEXT OTHER_LANGUAGE_CLOSE Other_language'''
    if len(t) == 9:
        t[0] = ('Other_language', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8])
    else:
        t[0] = ('Other_language', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9])

def p_Other_language2(t):
    '''Other_language : OTHER_LANGUAGE_OPEN OL_VERNACULAR_NAME DATA URL DATA DECLARATION_CLOSE TEXT OTHER_LANGUAGE_CLOSE
                      | OTHER_LANGUAGE_OPEN OL_VERNACULAR_NAME DATA URL DATA DECLARATION_CLOSE TEXT OTHER_LANGUAGE_CLOSE Other_language'''
    if len(t) == 9:
        t[0] = ('Other_language', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8])
    else:
        t[0] = ('Other_language', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9])


# Primary_institute section
def p_Primary_institute(t):
    '''Primary_institute : PRIMARY_INSTITUTE_OPEN URL WEB_PAGES DECLARATION_CLOSE TEXT PRIMARY_INSTITUTE_CLOSE
                         | PRIMARY_INSTITUTE_OPEN URL WEB_PAGES DECLARATION_CLOSE TEXT PRIMARY_INSTITUTE_CLOSE Primary_institute'''
    if len(t) == 7:
        t[0] = ('Primary_institute', t[1], t[2], t[3], t[4], t[5], t[6])
    else:
        t[0] = ('Primary_institute', t[1], t[2], t[3], t[4], t[5], t[6], t[7])

# See_reference section
def p_See_reference(t):
    '''See_reference : SEE_REFERENCE_OPEN TEXT SEE_REFERENCE_CLOSE
                     | SEE_REFERENCE_OPEN TEXT SEE_REFERENCE_CLOSE See_reference'''
    if len(t) == 4:
        t[0] = ('See_reference', t[1], t[2], t[3])
    else:
        t[0] = ('See_reference', t[1], t[2], t[3], t[4])

# Sites section
def p_Sites(t):
    '''Sites : Site
             | Site Sites'''
    if len(t) == 2:
        t[0] = ('Sites', t[1])
    else:
        t[0] = ('Sites', t[1], t[2])

def p_Site(t):
    '''Site : SITE_OPEN TITLE DATA URL WEB_PAGES LANGUAGE_M_URL WEB_PAGES DECLARATION_CLOSE Info_category Organization SITE_CLOSE'''
    t[0] = ('Site1', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11])
    
def p_Site2(t):
    '''Site : SITE_OPEN TITLE DATA URL WEB_PAGES LANGUAGE_M_URL WEB_PAGES DECLARATION_CLOSE Info_category Organization Standard_desc SITE_CLOSE'''
    t[0] = ('Site2', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11], t[12])

def p_Site3(t):
    '''Site : SITE_OPEN TITLE DATA URL WEB_PAGES DECLARATION_CLOSE Info_category Organization SITE_CLOSE'''
    t[0] = ('Site3', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9])

def p_Site4(t):
    '''Site : SITE_OPEN TITLE DATA URL WEB_PAGES DECLARATION_CLOSE Info_category Organization Standard_desc SITE_CLOSE'''
    t[0] = ('Site4', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10])

def p_Site5(t):
    '''Site : SITE_OPEN TITLE DATA URL WEB_PAGES DECLARATION_CLOSE Info_category SITE_CLOSE'''
    t[0] = ('Site5', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8])

def p_Site6(t):
    '''Site : SITE_OPEN TITLE DATA URL WEB_PAGES DECLARATION_CLOSE Organization SITE_CLOSE'''
    t[0] = ('Site6', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8])

def p_Site7(t):
    '''Site : SITE_OPEN TITLE DATA URL WEB_PAGES DECLARATION_CLOSE Standard_desc SITE_CLOSE'''
    t[0] = ('Site7', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8])

# Info_category section
def p_Info_category(t):
    '''Info_category : INFORMATION_CATEGORY_OPEN TEXT INFORMATION_CATEGORY_CLOSE
    | INFORMATION_CATEGORY_OPEN TEXT INFORMATION_CATEGORY_CLOSE Info_category'''
    if len(t) == 4:
        t[0] = ('Info_category', t[1], t[2], t[3])
    else:
        t[0] = ('Info_category', t[1], t[2], t[3], t[4])

# Organization section
def p_Organization(t):
    '''Organization : ORGANIZATION_OPEN TEXT ORGANIZATION_CLOSE
    | ORGANIZATION_OPEN TEXT ORGANIZATION_CLOSE Organization'''
    if len(t) == 4:
        t[0] = ('Organization', t[1], t[2], t[3])
    else:
        t[0] = ('Organization', t[1], t[2], t[3], t[4])

# Standard_desc section
def p_Standard_desc(t):
    '''Standard_desc : STANDARD_DESCRIPTION_OPEN TEXT STANDARD_DESCRIPTION_CLOSE
    | STANDARD_DESCRIPTION_OPEN TEXT STANDARD_DESCRIPTION_CLOSE Standard_desc'''
    if len(t) == 4:
        t[0] = ('Standard_desc', t[1], t[2], t[3])
    else:
        t[0] = ('Standard_desc', t[1], t[2], t[3], t[4])

# Related_topics section
def p_Related_topics(t):
    '''Related_topics : RELATED_TOPIC_OPEN URL WEB_PAGES ID NUMBER DECLARATION_CLOSE TEXT RELATED_TOPIC_CLOSE
                      | RELATED_TOPIC_OPEN URL WEB_PAGES ID NUMBER DECLARATION_CLOSE TEXT RELATED_TOPIC_CLOSE Related_topics'''
    if len(t) == 9:
        t[0] = ('Related_topics', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8])
    else:
        t[0] = ('Related_topics', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9])

# Qualifier section
def p_Qualifier(t):
    '''Qualifier : QUALIFIER_OPEN ID QUALIFIER_ID DECLARATION_CLOSE TEXT QUALIFIER_CLOSE'''
    t[0] = ('Qualifier', t[1], t[2], t[3], t[4], t[5], t[6])

def p_Empty(t):
    '''Empty :'''
    t[0] = ('Empty')

# Error rule for syntax errors
def p_error(p):
    if p:
        print(f"Syntax error at token {p.type}, line {p.lineno}")
    else:
        print("Syntax error at EOF")


# Build the parser
parser = yacc.yacc(debug=True)

# Function to parse the file content
def parse_file(filename):
    with open(filename, 'r') as file:
        data = file.read()
    result = parser.parse(data)
    print(result)

# Parse the XML file
parse_file('Entregable 3/mplus_topics_2024-08-10.xml')
