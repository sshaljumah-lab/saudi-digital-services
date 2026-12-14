"""Remove identifying style names and metadata from the anonymised submission files."""
import zipfile, shutil, sys, re, os
def scrub(path):
    tmp = path + '.tmp'
    with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.endswith('.xml') or item.filename.endswith('.rels'):
                s = data.decode('utf-8')
                s = s.replace('StyleSaleh', 'StyleBodyText').replace('Style Saleh', 'Style Body Text')
                if item.filename == 'docProps/core.xml':
                    s = re.sub(r'<cp:lastModifiedBy>[^<]*</cp:lastModifiedBy>', '<cp:lastModifiedBy></cp:lastModifiedBy>', s)
                    s = re.sub(r'<dc:creator>[^<]*</dc:creator>', '<dc:creator></dc:creator>', s)
                if item.filename == 'docProps/app.xml':
                    s = re.sub(r'<Company>[^<]*</Company>', '<Company></Company>', s)
                    s = re.sub(r'<Manager>[^<]*</Manager>', '<Manager></Manager>', s)
                data = s.encode('utf-8')
            zout.writestr(item, data)
    shutil.move(tmp, path)
for f in sys.argv[1:]:
    scrub(f); print('scrubbed', f)
