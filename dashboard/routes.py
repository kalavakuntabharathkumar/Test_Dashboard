import csv,io
from flask import Blueprint,render_template,request,redirect,url_for,flash,Response
from .db import rows
from .importer import import_junit
bp=Blueprint('main',__name__)
def load_mapping():
 try:
  with open('tests/traceability.csv',encoding='utf-8') as f:return {r['test_id']:r['requirement_id'] for r in csv.DictReader(f)}
 except FileNotFoundError:return {}
@bp.route('/',methods=['GET','POST'])
def index():
 if request.method=='POST':
  file=request.files.get('xml')
  if not file or not file.filename.endswith('.xml'):flash('Please choose a JUnit XML file.');return redirect(url_for('main.index'))
  try:flash(f'Imported {import_junit(file,load_mapping())} test results.')
  except Exception as e:flash(f'Import error: {e}')
  return redirect(url_for('main.index'))
 data=rows(); totals={k:sum(1 for x in data if x[2]==k) for k in ['Pass','Fail','Error','Skip']}; return render_template('index.html',data=data,totals=totals)
@bp.route('/export.csv')
def export():
 out=io.StringIO();w=csv.writer(out);w.writerow(['test_id','requirement_id','outcome','duration','run_at','message']);w.writerows(rows());return Response(out.getvalue(),mimetype='text/csv',headers={'Content-Disposition':'attachment; filename=traceability.csv'})
