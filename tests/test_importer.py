from dashboard.importer import import_junit
from dashboard.db import rows
from io import BytesIO

def test_junit_import_records_pass_and_fail():
 xml=b'<testsuite><testcase name="test_login" time="0.1"/><testcase name="test_export" time="0.2"><failure message="assertion">oops</failure></testcase></testsuite>'
 count=import_junit(BytesIO(xml),{'test_login':'REQ-AUTH','test_export':'REQ-EXPORT'}); assert count==2
 result=rows(); assert result[0][2] in ('Pass','Fail')

def test_skipped_import():
 xml=b'<testsuite><testcase name="skip" time="0"><skipped/></testcase></testsuite>'
 assert import_junit(BytesIO(xml),{})==1
