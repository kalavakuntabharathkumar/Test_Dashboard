from dashboard.importer import import_junit
from dashboard.routes import load_mapping
import_sample=open('sample-results.xml','rb');print('Imported',import_junit(import_sample,load_mapping()))
