import xml.etree.ElementTree as ET
from .db import add_result

def import_junit(fileobj,mapping):
 root=ET.parse(fileobj).getroot(); count=0
 for node in root.iter('testcase'):
  tid=node.attrib.get('name','unnamed'); req=mapping.get(tid,'Unmapped'); duration=float(node.attrib.get('time',0) or 0); outcome='Pass'; msg=''
  failure=node.find('failure'); error=node.find('error'); skipped=node.find('skipped')
  if failure is not None: outcome='Fail'; msg=(failure.attrib.get('message','')+' '+(failure.text or '')).strip()
  elif error is not None: outcome='Error'; msg=(error.attrib.get('message','')+' '+(error.text or '')).strip()
  elif skipped is not None: outcome='Skip'; msg=skipped.attrib.get('message','Skipped')
  add_result(tid,req,outcome,duration,msg); count+=1
 return count
