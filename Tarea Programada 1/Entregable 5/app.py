# Copyright Dannyel Obaldia <dannyel.obaldia@ucr.ac.cr> & Erick Sibaja <erick.sibaja@ucr.ac.cr>

# ------------------------------------------------------------
 # app.py
 #
 # Full app that parses a specific kind of xml and
 # displays the data in various ways. Has a plot
 # that searches via info category, a title search
 # a random search, a Google at home and an in-text
 # search.
 #
 # Seems to not run on all PC
 # FIX:
 # import sys
 # sys.setrecurionlimit(10**6)
 # ------------------------------------------------------------
import sys
import random
import re
from collections import Counter
import webbrowser

import matplotlib
matplotlib.use('Qt5Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from bs4 import BeautifulSoup
import ply.lex as lex
import ply.yacc as yacc
import numpy as np

from PyQt5.QtCore import Qt, QUrl, QTimer, QSize, QEvent
from PyQt5.QtGui import QCursor, QFont, QTextCursor, QIcon, QKeyEvent
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QMessageBox, QDialog,
                             QListWidget, QTextBrowser, QScrollArea,
                             QTreeWidget, QTreeWidgetItem, QSizePolicy, QHBoxLayout, QComboBox, QFileDialog)

healthTopicsTotal = 0
healthTopicDate = None
HealthTopicTime = None

class HealthTopic:
    def __init__(self, meta_desc=None, full_summary=None):
        self.data = {
            'meta_desc': meta_desc,
            'full_summary': full_summary,
            'title': None,
            'id': None,
            'date_created': None,
            'url': None,
            'language': None,
            'also_called': [],
            'groups': [],
            'language_mt': [],
            'descriptor': [],
            'qualifier': [],
            'other_language': [],
            'primary_institute': [],
            'see_reference': [],
            'site': [],
            'related_topics': []
        }

    def set_field(self, key, value):
        if key in self.data:
            self.data[key] = value
        else:
            raise KeyError(f"{key} no es un campo válido")

    def add_also_called(self, alias):
        self.data['also_called'].append(alias)

    def add_group(self, group):
        self.data['groups'].append(group)

    def add_language_mt(self, language_mt):
        self.data['language_mt'].append(language_mt)

    def add_descriptor(self, descriptor):
        self.data['descriptor'].append(descriptor)

    def add_qualifier(self, qualifier):
        self.data['qualifier'].append(qualifier)

    def add_other_language(self, other_language):
        self.data['other_language'].append(other_language)

    def add_primary_institute(self, primary_institute):
        self.data['primary_institute'].append(primary_institute)

    def add_see_reference(self, see_reference):
        self.data['see_reference'].append(see_reference)

    def add_site(self, site):
        self.data['site'].append(site)

    def add_related_topics(self, related_topics):
        self.data['related_topics'].append(related_topics)

    def __getattr__(self, attr):
        if attr in self.data:
            return self.data[attr]
        raise AttributeError(f"'HealthTopic' object has no attribute '{attr}'")

    def __repr__(self):
        return f"HealthTopic({self.data})"
    
    def __str__(self):
        # Customize how the HealthTopic is represented as a string
        title = self.data['title'] if self.data['title'] else "Untitled"
        summary = self.data['full_summary'] if self.data['full_summary'] else "No summary available."
        return f"{title}\nSummary: {summary}"

health_topics = []

health_topic_dict = {}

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
    'DATA',
    'TEXT',
)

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
    t.value = t.value[1:]
    return t

def t_HT_TIME(t):
    r'(0[0-9]|1[0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]"'
    t.value = t.value[:-1]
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
    r'''\"https?:\S+\"
    | \"https?:\/\/[^\"]+\"'''
    url = t.value[1:-1]

    if ',' in url:
        url = url.split(',')[0]
    
    t.value = url
    return t

def t_ID(t):
    r'(id=)|(ID=)'
    return t

def t_NUMBER(t):
    r'\"\d+\"'
    t.value = int(t.value[1:-1])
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
    r'"D[0-9]+"'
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
    r'"Q[0-9]+"'
    return t

def t_QUALIFIER_CLOSE(t):
    r'</qualifier>'
    return t

def t_DATA(t):
    r'"([^"]*)"'
    t.value = t.value[1:-1]
    return t

t_TEXT = r'[^<>\n]+'

def t_newline(t):
     r'\n+'
     t.lexer.lineno += len(t.value)

t_ignore  = ' \t'

def t_error(t):
    print("Illegal character '%s'" % t.value[0])
    t.lexer.skip(1)

lexer = lex.lex()

# PARSER

# no se si esto esta haciendo algo
precedence = (
    ('left', 'TITLE', 'URL'),
    ('left', 'LANGUAGE_M_URL'),
    ('left', 'OL_VERNACULAR_NAME'),
    ('left', 'INFORMATION_CATEGORY_OPEN', 'ORGANIZATION_OPEN', 'STANDARD_DESCRIPTION_OPEN')
)

# INICIAL
def p_Valid_xml(t):
    '''Valid_xml : Header Body'''
    t[0] = ('Valid_xml', t[1], t[2])

def p_Header(t):
    '''Header : XML_DECLARATION_OPEN XML_VERSION Version XML_ENCODING Encoder XML_DECLARATION_CLOSE DOCTYPE'''
    t[0] = ('Header', t[1], t[2], t[3], t[4], t[5], t[6], t[7])

def p_Version(t):
    '''Version : XML_VERSION_NUM'''
    t[0] = (t[1])

def p_Encoder(t):
    '''Encoder : XML_ENCODER'''
    t[0] = (t[1])

def p_Body(t):
    '''Body : HT_DECLARATION_OPEN HT_TOTAL NUMBER HT_DATE_GENERATED HT_DATE HT_TIME DECLARATION_CLOSE Health_topics HT_DECLARATION_CLOSE'''
    global healthTopicsTotal, healthTopicDate, HealthTopicTime
    healthTopicsTotal = t[3]
    healthTopicDate = t[5]
    HealthTopicTime = t[6]
    t[0] = ('Body', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8])

def p_Health_topics(t):
    '''Health_topics : Health_topic
                     | Health_topic Health_topics'''
    if len(t) == 2:
        t[0] = ('Health_topics', t[1])
    else:
        t[0] = ('Health_topics', t[1], t[2])

def p_Health_topic(t):
    '''Health_topic : HEALTH_TOPIC_OPEN Meta_desc Called Full_summary Groups Language_map_topic Mesh_heading Other_language Primary_institute Related_topics See_reference Sites HEALTH_TOPIC_CLOSE'''
    t[0] = ('Health_topic', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11], t[12], t[13])

def p_Called(t):
    '''Called : Also_called
    | Empty'''
    t[0] = ('Called', t[1])

def p_Meta_desc(t):
    '''Meta_desc : META_DESC DATA Title_section Url_section Id_section Language_section Date_section DECLARATION_CLOSE'''
    global HealthTopic
    topic = HealthTopic(meta_desc=t[2])
    topic.set_field('title', t[3][2])
    topic.set_field('id', t[5][2])
    topic.set_field('date_created', t[7][2])
    topic.set_field('url', t[4][2])
    topic.set_field('language', t[6][2])
    health_topics.append(topic)

    t[0] = ('Meta_desc', t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8])

def p_Title_section(t):
    '''Title_section : TITLE DATA'''
    t[0] = ('Title_section', t[1], t[2])

def p_Url_section(t):
    '''Url_section : URL WEB_PAGES'''
    t[0] = ('Url_section', t[1], t[2])

def p_Id_section(t):
    '''Id_section : ID NUMBER'''
    t[0] = ('Id_section', t[1], t[2])

def p_Language_section(t):
    '''Language_section : LANGUAGE DATA'''
    t[0] = ('Language_section', t[1], t[2])

def p_Date_section(t):
    '''Date_section : DATE_CREATED DATE'''
    t[0] = ('Date_section', t[1], t[2])

def p_Also_called(t):
    '''Also_called : ALSO_CALLED_OPEN TEXT ALSO_CALLED_CLOSE
                   | ALSO_CALLED_OPEN TEXT ALSO_CALLED_CLOSE Also_called'''
    alias = t[2]
    if len(t) == 4:
        if health_topics:
            health_topics[-1].add_also_called(alias)
    elif len(t) == 5:
        if health_topics:
            health_topics[-1].add_also_called(alias)

def p_Full_summary(t):
    '''Full_summary : FULL_SUMMARY_OPEN FULL_SUMMARY FULL_SUMMARY_CLOSE'''
    if health_topics:
        full_summary_text = t[2]
        health_topics[-1].set_field('full_summary', full_summary_text)


def p_Groups(t):
    '''Groups : Group
              | Group Groups'''
    if len(t) == 2:
        t[0] = ('Groups', t[1])
    else:
        t[0] = ('Groups', t[1], t[2])

def p_Group(t):
    '''Group : GROUP_OPEN ID NUMBER URL WEB_PAGES DECLARATION_CLOSE TEXT GROUP_CLOSE'''

    group_number = t[3]
    group_url = t[5]
    group_title = t[7]

    group = {
        'id': group_number,
        'url' : group_url,
        'title': group_title
    }

    if health_topics:
        health_topics[-1].add_group(group)

def p_Group2(t):
    '''Group : GROUP_OPEN URL WEB_PAGES ID NUMBER DECLARATION_CLOSE TEXT GROUP_CLOSE'''

    group_number = t[5]
    group_url = t[3]
    group_title = t[7]

    group = {
        'id': group_number,
        'url' : group_url,
        'title': group_title
    }

    if health_topics:
        health_topics[-1].add_group(group)


def p_Language_map_topic(t):
    '''Language_map_topic : Language_mt Language_map_topic
                          | Empty'''
    if len(t) == 2:
        t[0] = ('Language_map_topic', t[1])
    else:
        t[0] = ('Language_map_topic', t[1], t[2])

def p_Language_mt(t):
    '''Language_mt : LANGUAGE_MT_OPEN URL WEB_PAGES ID NUMBER LANGUAGE DATA DECLARATION_CLOSE TEXT LANGUAGE_MT_CLOSE'''
    
    lang_mt_url = t[3]
    lang_mt_id = t[5]
    lang_mt_language = t[7]
    lang_mt_text = t[9]

    language_mt = {
        'url':lang_mt_url,
        'id':lang_mt_id,
        'language':lang_mt_language,
        'title': lang_mt_text
    }

    if health_topics:
        health_topics[-1].add_language_mt(language_mt)
        


def p_Mesh_heading(t):
    '''Mesh_heading : MESH_HEADING_OPEN Descriptor MESH_HEADING_CLOSE Mesh_heading
                    | MESH_HEADING_OPEN Descriptor Qualifier MESH_HEADING_CLOSE Mesh_heading
                    | Empty'''

    if len(t) == 5:
        t[0] = ('Mesh_heading', t[1], t[2], t[3], t[4])
    elif len(t) == 2:
        t[0] = ('Mesh_heading', t[1])
    else:
        t[0] = ('Mesh_heading', t[1], t[2], t[3], t[4], t[5])

def p_Descriptor(t):
    '''Descriptor : DESCRIPTOR_OPEN ID DESCRIPTOR_ID DECLARATION_CLOSE TEXT DESCRIPTOR_CLOSE'''
    
    descriptor_id = t[3]
    descriptor_text = t[5]

    descriptor = {
        'descriptor_id':descriptor_id,
        'title':descriptor_text
    }

    if health_topics:
        health_topics[-1].add_descriptor(descriptor)


def p_Qualifier(t):
    '''Qualifier : QUALIFIER_OPEN ID QUALIFIER_ID DECLARATION_CLOSE TEXT QUALIFIER_CLOSE'''
    
    qualifier_id = t[3]
    qualifier_text = t[5]

    qualifier = {
        'qualifier_id':qualifier_id,
        'title':qualifier_text
    }

    if health_topics:
        health_topics[-1].add_qualifier(qualifier)


def p_Other_language(t):
    '''Other_language : OTHER_LANGUAGE_OPEN OL_VERNACULAR_NAME DATA URL WEB_PAGES DECLARATION_CLOSE TEXT OTHER_LANGUAGE_CLOSE Other_language'''
    
    other_language_vernacular = t[3]
    other_language_url = t[5]
    other_language_english_name = t[7]

    other_language = {
        'vernacular_name': other_language_vernacular,
        'url': other_language_url,
        'language_tag': other_language_english_name
    }

    if health_topics:
        health_topics[-1].add_other_language(other_language)
    
def p_Other_language2(t):
    '''Other_language : OTHER_LANGUAGE_OPEN URL WEB_PAGES OL_VERNACULAR_NAME DATA DECLARATION_CLOSE TEXT OTHER_LANGUAGE_CLOSE Other_language'''

    other_language_url = t[3]
    other_language_vernacular = t[5]
    other_language_english_name = t[7]

    other_language = {
        'url':other_language_url,
        'vernacular_name':other_language_vernacular,
        'language_tag':other_language_english_name
    }

    if health_topics:
        health_topics[-1].add_other_language(other_language)
    
def p_Other_language3(t):
    '''Other_language : Empty'''

def p_Primary_institute(t):
    '''Primary_institute : PRIMARY_INSTITUTE_OPEN Primary_institute_attribute DECLARATION_CLOSE TEXT PRIMARY_INSTITUTE_CLOSE Primary_institute'''
    
    primary_institute_url = t[2][2]
    primary_institute_title = t[4]

    primary_institute = {
        'url':primary_institute_url,
        'title':primary_institute_title
    }

    if health_topics:
        health_topics[-1].add_primary_institute(primary_institute)

def p_Primary_institute2(t):
    '''Primary_institute : Empty'''

def p_Primary_institute_attribute(t):
    '''Primary_institute_attribute : URL WEB_PAGES'''
    t[0] = ('Primary_institute_attribute', t[1], t[2])

def p_See_reference(t):
    '''See_reference : SEE_REFERENCE_OPEN TEXT SEE_REFERENCE_CLOSE See_reference
                     | Empty'''
    if len(t) == 5:
        see_reference_title = t[2]

        if health_topics:
            health_topics[-1].add_see_reference(see_reference_title)

def p_Sites(t):
    '''Sites : Site
             | Site Sites'''
    if len(t) == 2:
        t[0] = ('Sites', t[1])
    else:
        t[0] = ('Sites', t[1], t[2])

def p_Site(t):
    '''Site : SITE_OPEN TITLE DATA URL WEB_PAGES LANGUAGE_M_URL WEB_PAGES DECLARATION_CLOSE Info_category Organization Standard_desc SITE_CLOSE'''
    t[0] = ('Site1', t[1], t[2], t[3], t[4], t[5])

    site_title = t[3]
    site_url = t [5]
    site_map_url = t[7]

    if (len(t[9]) != 1):
        site_info = t[9][2]
    else:
        site_info = None
    
    if (len(t[10]) == 5):
        site_org = t[10][2]
    else:
        site_org = None
        
    if (len(t[11]) == 5):
        site_desc = t[11][2]
    else:
        site_desc = None

    site = {
        'title': site_title,
        'url': site_url,
        'map_url': site_map_url,
        'info': site_info,
        'org': site_org,
        'desc': site_desc        
    }

    if health_topics:
        health_topics[-1].add_site(site)

def p_Site2(t):
    '''Site : SITE_OPEN URL WEB_PAGES TITLE DATA LANGUAGE_M_URL WEB_PAGES DECLARATION_CLOSE Info_category Organization Standard_desc SITE_CLOSE'''
    t[0] = ('Site1', t[1], t[2], t[3], t[4], t[5])

    site_title = t[5]
    site_url = t [3]
    site_map_url = t[7]
    if (len(t[9]) != 1):
        site_info = t[9][2]
    else:
        site_info = None

    if (len(t[10]) == 5):
        site_org = t[10][2]
    else:
        site_org = None
        
    if (len(t[11]) == 5):
        site_desc = t[11][2]
    else:
        site_desc = None

    site = {
        'title': site_title,
        'url': site_url,
        'map_url': site_map_url,
        'info': site_info,
        'org': site_org,
        'desc': site_desc        
    }

    if health_topics:
        health_topics[-1].add_site(site)

def p_Site3(t):
    '''Site : SITE_OPEN TITLE DATA URL WEB_PAGES DECLARATION_CLOSE Info_category Organization Standard_desc SITE_CLOSE'''
    t[0] = ('Site1', t[1], t[2], t[3], t[4], t[5])

    site_title = t[3]
    site_url = t [5]
    if (len(t[7]) != 1):
        site_info = t[7][2]
    else:
        site_info = None

    if (len(t[8]) == 5):
        site_org = t[8][2]
    else:
        site_org = None
        
    if (len(t[9]) == 5):
        site_desc = t[9][2]
    else:
        site_desc = None

    site = {
        'title': site_title,
        'url': site_url,
        'info': site_info,
        'org': site_org,
        'desc': site_desc        
    }

    if health_topics:
        health_topics[-1].add_site(site)

def p_Site4(t):
    '''Site : SITE_OPEN URL WEB_PAGES TITLE DATA DECLARATION_CLOSE Info_category Organization Standard_desc SITE_CLOSE'''
    t[0] = ('Site1', t[1], t[2], t[3], t[4], t[5])

    site_title = t[5]
    site_url = t [3]
    if (len(t[7]) != 1):
        site_info = t[7][2]
    else:
        site_info = None

    if (len(t[8]) == 5):
        site_org = t[8][2]
    else:
        site_org = None
        
    if (len(t[9]) == 5):
        site_desc = t[9][2]
    else:
        site_desc = None

    site = {
        'title': site_title,
        'url': site_url,
        'info': site_info,
        'org': site_org,
        'desc': site_desc        
    }

    if health_topics:
        health_topics[-1].add_site(site)

def p_Info_category(t):
    '''Info_category : INFORMATION_CATEGORY_OPEN TEXT INFORMATION_CATEGORY_CLOSE
    | INFORMATION_CATEGORY_OPEN TEXT INFORMATION_CATEGORY_CLOSE Info_category'''
    if len(t) == 4:
        t[0] = ('Info_category', t[1], t[2], t[3])
    else:
        t[0] = ('Info_category', t[1], t[2], t[3], t[4])

def p_Organization(t):
    '''Organization : ORGANIZATION_OPEN TEXT ORGANIZATION_CLOSE Organization
    | Empty'''
    if len(t) == 2:
        t[0] = ('Organization', t[1])
    else:
        t[0] = ('Organization', t[1], t[2], t[3], t[4])

def p_Standard_desc(t):
    '''Standard_desc : STANDARD_DESCRIPTION_OPEN TEXT STANDARD_DESCRIPTION_CLOSE Standard_desc
    | Empty'''
    if len(t) == 2:
        t[0] = ('Standard_desc', t[1])
    else:
        t[0] = ('Standard_desc', t[1], t[2], t[3], t[4])

def p_Related_topics(t):
    '''Related_topics : RELATED_TOPIC_OPEN URL WEB_PAGES ID NUMBER DECLARATION_CLOSE TEXT RELATED_TOPIC_CLOSE Related_topics'''
    related_topics_url = t[3]
    related_topics_id = t[5]
    related_topics_title = t[7]

    related_topics = {
        'url':related_topics_url,
        'id':related_topics_id,
        'title':related_topics_title
    }

    if health_topics:
        health_topics[-1].add_related_topics(related_topics)
    

def p_Related_topics2(t):
    '''Related_topics : Empty'''


def p_Empty(t):
    '''Empty :'''
    t[0] = ('Empty')

# ESTO NUNCA SIRVIO
def p_error(p):
    # La verdad se queda asi, no tengo idea de como hacerlo servir
    print(f"Syntax error at token {p.type}, line {p.lineno}")

parser = yacc.yacc()

def parse_file(filename):
    with open(filename, 'r') as file:
        data = file.read()
    result = parser.parse(data)

parse_file('mplus.xml')

for topic in health_topics:
    title = topic.title
    if title:
        health_topic_dict[title] = topic
    else:
        print(f"HealthTopic {topic} has no title and was not added to the dictionary")

# TESTING AREA

from collections import Counter

site_info_dict = {}

for topic in health_topics:
    title = topic.data['title']
    
    if title:
        # To prevent duplicate additions for the same topic, track which 'info' has already been processed
        processed_infos = set()
        
        for site_entry in topic.data['site']:
            site_info = site_entry.get('info', None)
            
            if site_info and site_info not in processed_infos:
                processed_infos.add(site_info)
                
                if site_info not in site_info_dict:
                    # Initialize the entry with a counter and a set for unique titles
                    site_info_dict[site_info] = (1, {title})
                else:
                    # Increment the counter only if the title is not already in the set
                    count, title_set = site_info_dict[site_info]
                    
                    if title not in title_set:
                        title_set.add(title)
                        site_info_dict[site_info] = (count + 1, title_set)

    else:
        print(f"HealthTopic {topic} has no title and was not added to the dictionary")

# Now, create a Counter for site_info counts to find the most common ones
site_info_counter = Counter()

for site_info, (count, titles) in site_info_dict.items():
    site_info_counter[site_info] = count

class MyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Health Topics Parser')
        self.setGeometry(100, 100, 300, 300)

        self.setStyleSheet("""
            QLabel {
                font-size: 14px;
                color: #333;
            }
            QPushButton {
                background-color: #93D296;/*#cdd293;*//*#4CAF50;*/ /* Green */
                color: black;
                border: none;
                padding: 10px 15px;
                border-radius: 5px;
                font-size: 14px;
                /*font-weight: bold;*/
                margin: 5px 0;
            }
            QPushButton:hover {
                background-color: #45a049; /* Darker green */
            }
        """)

        layout = QVBoxLayout()
        layout.setSpacing(10)

        self.total_label = QLabel(f"<b>Total Health Topics:</b> {healthTopicsTotal}", self)
        self.date_label = QLabel(f"<b>Date & time:</b> {healthTopicDate}  {HealthTopicTime}", self)


        # Add labels to layout
        layout.addWidget(self.total_label)
        layout.addWidget(self.date_label)

        # Create buttons with icons
        btn1 = QPushButton('Show Topics', self)
        btn1.setIcon(QIcon('icons/show.png'))
        btn1.setIconSize(QSize(24, 24))
        btn1.clicked.connect(self.show_topics)

        btn2 = QPushButton('Information Category Statistics', self)
        btn2.setIcon(QIcon('icons/stats.png'))
        btn2.setIconSize(QSize(24, 24))
        btn2.clicked.connect(self.information_category_plot)

        btn3 = QPushButton('Random Result (I\'m feeling lucky)', self)
        btn3.setIcon(QIcon('icons/rng.png')) 
        btn3.setIconSize(QSize(24, 24))
        btn3.clicked.connect(self.select_random_item)

        btn4 = QPushButton('Exit', self)
        #btn4.setIcon(QIcon('icons/exit.png'))
        #btn4.setIconSize(QSize(24, 24))
        btn4.clicked.connect(self.close)

        btn5 = QPushButton('Search Bar', self)
        btn5.setIcon(QIcon('icons/search.png'))
        btn5.setIconSize(QSize(24, 24))
        btn5.clicked.connect(self.search_dialog)

        # Add buttons to layout
        layout.addWidget(btn5)
        layout.addWidget(btn1)
        layout.addWidget(btn2)
        layout.addWidget(btn3)
        layout.addWidget(btn4)

        self.setLayout(layout)

    def show_topics(self):
        global health_topic_dict

        # Check the number of topics
        if not health_topic_dict:
            QMessageBox.information(self, 'Health Topics', 'No titles available.')
            return

        # Create a dialog to display all titles
        dialog = QDialog(self)
        dialog.setWindowTitle('All Health Topics')
        dialog.setGeometry(150, 150, 600, 900)

        layout = QVBoxLayout(dialog)

        # Create a QLineEdit to search by title
        search_label = QLabel('Search titles:', dialog)
        search_input = QLineEdit(dialog)
        search_input.setPlaceholderText('Type to search...')

        # Create a QComboBox for sorting
        sort_label = QLabel('Sort by:', dialog)
        sort_combo = QComboBox(dialog)
        sort_combo.addItems(['Ascending', 'Descending'])

        # Create a list widget to display filtered and sorted titles
        list_widget = QListWidget(dialog)

        def update_filtered_list():
            """Update the list widget based on the search query and sort order."""
            search_text = search_input.text().lower()
            sorted_titles = sorted(health_topic_dict.keys(), reverse=sort_combo.currentText() == 'Descending')
            list_widget.clear()

            # Filter titles by search text
            for title in sorted_titles:
                if search_text in title.lower():
                    list_widget.addItem(title)

        # Connect the search input and sort combo changes to the update function
        search_input.textChanged.connect(update_filtered_list)
        sort_combo.currentIndexChanged.connect(update_filtered_list)

        # Add the search input, sort combo, and labels to the layout
        layout.addWidget(search_label)
        layout.addWidget(search_input)
        layout.addWidget(sort_label)
        layout.addWidget(sort_combo)

        # Add the list widget to the layout
        layout.addWidget(list_widget)

        # Connect item clicked signal to display the corresponding description
        list_widget.itemClicked.connect(lambda item: self.display_topic_details(item.text()))

        # Create a back button
        back_button = QPushButton('Back', dialog)
        back_button.clicked.connect(dialog.reject)

        # Add the back button to the layout
        layout.addWidget(back_button)

        # Initialize the list with all topics
        update_filtered_list()

        # Show the dialog
        dialog.exec_()

    def export_topic_details(self, title):
        global health_topic_dict
        topic = health_topic_dict.get(title, None)

        if topic is not None:
            # Open a dialog to select the file path
            options = QFileDialog.Options()
            file_name, _ = QFileDialog.getSaveFileName(self, "Save File", f"{title}_details.txt", "Text Files (*.txt);;All Files (*)", options=options)

            if file_name:
                with open(file_name, "w") as file:
                    # Write basic details
                    file.write(f"Title: {title}\n")
                    file.write(f"TLDR: {topic.meta_desc}\n")
                    file.write("\n")
                    file.write(f"Date Created: {topic.date_created}\n")
                    file.write("\n")
                    # Write "Also Called" section
                    if topic.also_called:
                        file.write("Also Called:\n")
                        for item in topic.also_called:
                            file.write(f"- {item}\n")
                    else:
                        file.write("Also Called: None\n")
                    file.write("\n")

                    # Write "Other Language" section
                    if topic.other_language:
                        file.write("Other Language:\n")
                        for lang in topic.other_language:
                            vernacular_name = lang.get('language_tag', 'N/A')
                            url = lang.get('url', '#')
                            file.write(f"{vernacular_name}: {url}\n")
                    else:
                        file.write("Other Language: None\n")
                    file.write("\n")

                    # Process the Full Summary to remove HTML tags but keep structure
                    soup = BeautifulSoup(topic.full_summary, 'html.parser')

                    for element in soup.find_all(True):
                        if element.name == 'p':
                            file.write(f"\n{element.get_text(strip=True)}\n")
                        elif element.name == 'ul':
                            for li in element.find_all('li'):
                                item_text = li.get_text(strip=True)
                                file.write(f"- {item_text}\n")
                            file.write("\n")
                        elif element.name == 'h3':
                            file.write(f"\n{element.get_text(strip=True)}\n")
                    file.write("\n")

                    # Write "Primary Institute" section
                    if topic.primary_institute:
                        file.write("Primary Institute:\n")
                        for institute in topic.primary_institute:
                            institute_url = institute.get('url', '#')
                            institute_title = institute.get('title', 'N/A')
                            file.write(f"{institute_title}: {institute_url}\n")

                    file.write("\n")
                    # Write "Related Topics" section
                    if topic.related_topics:
                        file.write("Related Topics:\n")
                        for related in topic.related_topics:
                            related_url = related.get('url', '#')
                            related_title = related.get('title', 'N/A')
                            file.write(f"{related_title}: {related_url}\n")

                    file.write("\n")
                    # Write "Site" section
                    if topic.site:
                        file.write("Sites:\n")
                        for site in topic.site:
                            site_url = site.get('url', '#')
                            site_title = site.get('title', 'N/A')
                            site_info = site.get('info', 'N/A')
                            site_org = site.get('org', 'N/A')
                            site_desc = site.get('desc', 'N/A')
                            file.write(f"Site Title: {site_title}\n")
                            file.write(f"  URL: {site_url}\n")
                            file.write(f"  Info: {site_info}\n")
                            file.write(f"  Organization: {site_org}\n")
                            file.write(f"  Description: {site_desc}\n")

    def display_topic_details(self, title):
        global health_topic_dict
        topic = health_topic_dict.get(title, None)
        if topic is not None:
            # Create a dialog to display the full summary in HTML format
            dialog = QDialog(self)
            dialog.setWindowTitle(title)
            dialog.setGeometry(150, 150, 1400, 900)
            layout = QVBoxLayout(dialog)
            # Create a QTextBrowser
            text_browser = QTextBrowser(dialog)
            text_browser.setOpenExternalLinks(True)
            text_browser.setReadOnly(True)
            # Prepare additional text content
            additional_text = f"""
            <h3>Details</h3>
            <p><strong>TLDR:</strong> {topic.meta_desc}</p>
            <p><strong>Date Created:</strong> {topic.date_created}</p>
            """
            # Handle the "also called" section
            if topic.also_called:
                also_called_list_items = ''.join(f'<li>{item}</li>' for item in topic.also_called)
                additional_text += f"<p><strong>Also Called:</strong></p><ul>{also_called_list_items}</ul>"
            # Handle the "other language reference"
            if topic.other_language:
                vernacular_names = []
                urls = []
                for lang in topic.other_language:
                    vernacular_name = lang.get('language_tag', 'N/A')
                    url = lang.get('url', '#')
                    vernacular_names.append(vernacular_name)
                    urls.append(url)
                urls_str = ', '.join(f'<a href="{url}">{name}</a>' for name, url in zip(vernacular_names, urls))
                additional_text += f'<p><strong>Other Language:</strong> {urls_str}</p>'
            else:
                additional_text += "<p><strong>Other Language:</strong> None</p>"
            # Add Full Summary
            combined_html = f"""
            {additional_text}
            <h3>Full Summary</h3>
            {topic.full_summary}
            """
            # Handle the "primary institute" section
            if topic.primary_institute:
                for institute in topic.primary_institute:
                    institute_url = institute.get('url', '#')
                    institute_title = institute.get('title', 'N/A')
                    combined_html += f'<p><strong>Primary Institute:</strong> <a href="{institute_url}">{institute_title}</a></p>'
            # Handle the "related topics" section
            if topic.related_topics:
                combined_html += "<h3>Related Topic</h3>"
                for related in topic.related_topics:
                    related_url = related.get('url', '#')
                    related_title = related.get('title', 'N/A')
                    combined_html += f'<p><a href="{related_url}">{related_title}</a></p>'
            combined_html += "<h3>Learn More</h3>"
            # Handle the "site" section
            if topic.site:
                for site in topic.site:
                    site_url = site.get('url', '#')
                    site_title = site.get('title', 'N/A')
                    site_info = site.get('info', 'N/A')
                    site_org = site.get('org', 'N/A')
                    site_desc = site.get('desc', 'N/A')
                    site_info_html = f"<p><strong>Site Title:</strong> <a href='{site_url}'>{site_title}</a><br>"
                    site_info_html += f"<strong>Information Category:</strong> {site_info}<br>"
                    site_info_html += f"<strong>Organization:</strong> {site_org}<br>"
                    site_info_html += f"<strong>Description:</strong> {site_desc}</p>"
                    combined_html += site_info_html
            # Set the combined HTML content
            text_browser.setHtml(combined_html)
            # Search field and button
            search_layout = QHBoxLayout()
            search_field = QLineEdit(dialog)
            search_button = QPushButton('Search', dialog)
            search_layout.addWidget(search_field)
            search_layout.addWidget(search_button)
            layout.addLayout(search_layout)
            # Define the search function
            def search_in_text():
                search_text = search_field.text()
                if not text_browser.find(search_text):
                    # If not found, move cursor to the beginning and search again
                    cursor = text_browser.textCursor()
                    cursor.movePosition(QTextCursor.Start)
                    text_browser.setTextCursor(cursor)
                    # Search again from the beginning
                    text_browser.find(search_text)
            # Connect search button to the function
            search_button.clicked.connect(search_in_text)
            # Connect the anchorClicked signal to open links
            text_browser.anchorClicked.connect(self.open_link)
            layout.addWidget(text_browser)
            # Add Export button
            export_button = QPushButton('Export', dialog)
            export_button.clicked.connect(lambda: self.export_topic_details(title))
            layout.addWidget(export_button)
            close_button = QPushButton('Close', dialog)
            close_button.clicked.connect(dialog.accept)
            layout.addWidget(close_button)
            # Handle Enter Key to not close QDialog and also click search button
            def keyPressEvent(event):
                if event.key() in (Qt.Key_Return, Qt.Key_Enter):
                    # If the Enter key is pressed while the search field is focused, trigger the search button
                    if search_field.hasFocus():
                        search_button.click()
                        return
                # Otherwise, pass the event to the base class to handle default behavior
                super(QDialog, dialog).keyPressEvent(event)
            # Assign the keyPressEvent to the dialog
            dialog.keyPressEvent = keyPressEvent
            dialog.exec_()

    def open_link(self, url: QUrl):
        webbrowser.open(url.toString())

    def information_category_plot(self):
        global health_topic_dict, site_info_dict
    
        # Ensure site_info_dict is populated
        if not site_info_dict:
            print("No site info data available. Please run the data aggregation first.")
            return
    
        # Create a Counter from site_info_dict to use for most_common
        site_info_counter = Counter()
    
        # Convert site_info_dict to a Counter for easy access to most common items
        for info, (count, titles) in site_info_dict.items():
            site_info_counter[info] = count
    
        # Create the bar chart for top 20 'info' categories
        top_20_infos = site_info_counter.most_common(20)
        if top_20_infos:
            infos, counts = zip(*top_20_infos)
        else:
            print("No data available for plotting.")
            return
    
        # Create the dialog to show all info and associated titles
        dialog = QDialog(self)
        dialog.setWindowTitle('Information Categories Statistics')
    
        # Set a minimum size to prevent the window from becoming too small
        dialog.setMinimumSize(1400, 900)
    
        # Main layout for the dialog
        layout = QVBoxLayout(dialog)
    
        # Create a QWidget to hold the plot and tree widget horizontally
        main_widget = QWidget(dialog)
        main_layout = QHBoxLayout(main_widget)
    
        
        # Create a list of colors, one for each bar
        colors = plt.get_cmap('Pastel2')(np.linspace(0, 1, len(infos)))

        # Create the figure for the plot
        fig, ax = plt.subplots(figsize=(8, 6))
        bars = ax.barh(infos, counts, color=colors)
        ax.set_xlabel('Entry Count')
        ax.set_title('Distribution of Entries Across the Top Categories')
        ax.invert_yaxis()

        # Add labels inside each bar
        for bar in bars:
            ax.text(bar.get_width() - 0.1, bar.get_y() + bar.get_height() / 2,
                    str(bar.get_width()), va='center', ha='right')

    
        plt.tight_layout()
    
        # Create a FigureCanvas and add it to the horizontal layout
        canvas = FigureCanvas(fig)
        canvas.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
    
        # Add the canvas to the main layout
        main_layout.addWidget(canvas)
    
        # Create a QTreeWidget to display site_info and its associated titles
        tree_widget = QTreeWidget(dialog)
        tree_widget.setHeaderLabel("Info Categories")
        tree_widget.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
    
        # Populate the tree widget with sections for each info
        for info, (count, titles) in site_info_dict.items():
            info_item = QTreeWidgetItem(tree_widget, [f"{info} (Count: {count})"])
            
            for title in titles:
                title_item = QTreeWidgetItem(info_item, [title])
                info_item.addChild(title_item)
    
        # Connect item clicked signal to display topic details when a title is clicked
        tree_widget.itemClicked.connect(lambda item, column: self.display_topic_details(item.text(column)))
    
        # Add the tree widget to the main layout
        main_layout.addWidget(tree_widget)
    
        # Add the main layout to the dialog's layout
        layout.addWidget(main_widget)
    
        # Create a back button
        back_button = QPushButton('Back', dialog)
        back_button.clicked.connect(dialog.reject)
        
        layout.addWidget(back_button)

        # Ignore enter key closing dialog
        def keyPressEvent(event):
            if event.key() in (Qt.Key_Return, Qt.Key_Enter):
                return
            super(QDialog, dialog).keyPressEvent(event)

        # Assign the keyPressEvent to the dialog
        dialog.keyPressEvent = keyPressEvent
    
        dialog.exec_()
    
        plt.close(fig)

    def check_dialog_closed(self, dialog):
        if not dialog.isVisible():
            plt.close()

    def on_info_item_clicked(self, text):
        # Extract the title from the clicked list item
        info, title = text.split(' -> ')
        self.display_topic_details(title)

    def select_random_item(self, text):
        global health_topic_dict

        # Check the number of topics
        if not health_topic_dict:
            QMessageBox.information(self, 'Health Topics', 'No titles available.')
            return
        
        random_title = random.choice(list(health_topic_dict.keys()))

        self.display_topic_details(random_title)

    def search_dialog(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Search Bar")

        # Size the dialog window
        dialog.setMinimumSize(1400, 900)
        dialog.setMaximumSize(1600, 1200)

        # Spacing
        dialog_layout = QVBoxLayout(dialog)
        dialog_layout.setContentsMargins(10, 10, 10, 10)
        dialog_layout.setSpacing(10)

        search_bar = QLineEdit(dialog)
        search_bar.setPlaceholderText("Enter search query...")
        search_bar.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        # Results found label
        results_count_label = QLabel("Results found: 0", dialog)
        results_count_label.setFont(QFont("Arial", 11))

        # Scroll area
        scroll_area = QScrollArea(dialog)
        scroll_area.setWidgetResizable(True)
        scroll_area.setMinimumHeight(200)

        # Results
        results_widget = QWidget()
        results_layout = QVBoxLayout(results_widget)

        scroll_area.setWidget(results_widget)

        # Search box
        dialog_layout.addWidget(QLabel("Search:"))
        dialog_layout.addWidget(search_bar)
        dialog_layout.addWidget(results_count_label)
        dialog_layout.addWidget(scroll_area) 

        # Exit
        close_button = QPushButton("Close", dialog)
        close_button.clicked.connect(dialog.accept)
        dialog_layout.addWidget(close_button)

        # Debouncing (control updates)
        search_timer = QTimer(dialog)
        search_timer.setInterval(1000)
        search_timer.setSingleShot(True)

        def on_text_change():
            search_timer.start()

        def perform_search():
            query = search_bar.text().strip()
            for i in reversed(range(results_layout.count())):
                widget = results_layout.itemAt(i).widget()
                if widget is not None:
                    widget.deleteLater()

            if query:
                results = self.search_in_dictionary(query)
                num_results = len(results)
                results_count_label.setText(f"Results found: {num_results}")

                if results:
                    for key, match in results.items():
                        if match:
                            clean_match = match.strip()
                            snippet = self.get_snippet(query, clean_match).strip()
                            highlighted_text = self.highlight_query(query, snippet)

                            if snippet == "":
                                for idx in [0, 10]:
                                    snippet = self.get_snippet(query, clean_match, 4 - idx, 10 + idx).strip()
                                    if snippet != "":
                                        break

                            # Labels to display results
                            result_label = QLabel(f"<b>{key}:</b> {highlighted_text}", dialog)
                            result_label.setOpenExternalLinks(True)
                            result_label.setTextFormat(Qt.RichText)
                            result_label.setTextInteractionFlags(Qt.TextBrowserInteraction)
                            result_label.setCursor(QCursor(Qt.PointingHandCursor))

                            #font
                            font = result_label.font()
                            font.setPointSize(12) 
                            result_label.setFont(font)

                            # Label style, can be changed later
                            result_label.setStyleSheet("""
                                QLabel {
                                    border: 1px solid #ccc;  /* Light gray border */
                                    border-radius: 5px;      /* Rounded corners */
                                    padding: 10px;           /* Padding inside the label */
                                    margin: 5px;             /* Space between labels */
                                    background-color: #f9f9f9; /* Light background color */
                                }
                            """)

                            # Connect
                            result_label.mousePressEvent = lambda event, k=key: self.on_label_clicked(k)

                            results_layout.addWidget(result_label)

                    results_layout.addStretch()
                else:
                    no_results_label = QLabel("<i>No results found.</i>", dialog)
                    no_results_label.setFont(QFont("Arial", 12))
                    results_layout.addWidget(no_results_label)
            else:
                results_count_label.setText("Results found: 0")

        search_bar.textChanged.connect(on_text_change)
        search_timer.timeout.connect(perform_search)

        # Ignore enter key closing dialog
        def keyPressEvent(event):
            if event.key() in (Qt.Key_Return, Qt.Key_Enter):
                return
            super(QDialog, dialog).keyPressEvent(event)

        # Assign the keyPressEvent to the dialog
        dialog.keyPressEvent = keyPressEvent

        dialog.setLayout(dialog_layout)
        dialog.exec_()

    def on_label_clicked(self, key):
        # Clickable labels to display topic details 
        self.display_topic_details(key)

    # Function to get snippet around the match
    def get_snippet(self, query, text, words_before=4, words_after=10):
        # Delete html tags to not show them in results
        soup = BeautifulSoup(text, "html.parser")
        clean_text = soup.get_text()
        
        # Prepare text
        clean_text = re.sub(r'\s+', ' ', clean_text)
        clean_text = clean_text.strip()
        
        # Matching pattern based on query
        pattern = r'\b' + re.escape(query) + r'\b'
        match = re.search(pattern, clean_text, re.IGNORECASE)

        # If no match with strict boundaries, try without word boundaries
        if not match:
            pattern = re.escape(query)
            match = re.search(pattern, text, re.IGNORECASE)

        # Not found
        if not match:
            return ""
        
        words = re.split(r'\s+', clean_text)
        
        start_word_index = len(re.split(r'\s+', clean_text[:match.start()]))
        end_word_index = min(len(words), start_word_index + words_after + 1)
        start_idx = max(0, start_word_index - words_before)

        snippet = ' '.join(words[start_idx:end_word_index])
        return snippet

    # Highlight matched result, visual effect
    def highlight_query(self, query, text):
        pattern = re.escape(query)
        highlighted_text = re.sub(pattern, lambda m: f"<span style='background-color: yellow; color: black;'>{m.group(0)}</span>", text, flags=re.IGNORECASE)
        return highlighted_text

    # Search function
    def search_in_dictionary(self, query):
        global health_topic_dict
        
        results = {}
        pattern = re.compile(re.escape(query), re.IGNORECASE)

        # Iterate over the dictionary to check for matches
        for title, topic in health_topic_dict.items():
            match_found = None
            
            # Check if the query matches the title
            if pattern.search(title):
                match_found = topic.title
            
            # Check if the query matches the meta description
            if not match_found and pattern.search(topic.meta_desc):
                match_found = topic.meta_desc
            
            # Check if the query matches in the "also called" field (if available)
            if not match_found and topic.also_called:
                for alias in topic.also_called:
                    if pattern.search(alias):
                        match_found = alias
                        break
            
            # Check if the query matches the full summary
            if not match_found and pattern.search(topic.full_summary):
                match_found = topic.full_summary

            # Check if the query matches the site titles
            if not match_found and topic.site:
                for site_title in topic.site:
                    site_title_text = site_title.get('title', '')
                    if pattern.search(site_title_text):
                        match_found = site_title_text
                        break
            
            # If a match was found, add it to the results
            if match_found:
                if match_found != " ":
                    results[title] = match_found

        return results

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MyApp()
    ex.show()
    sys.exit(app.exec_())
    
