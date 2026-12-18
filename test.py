"""Smoke test with synthetic StarDict records. Run from the repository root."""
import struct
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile

with tempfile.TemporaryDirectory() as tmp:
    path = tmp + '/sample.zip'
    first = '*[abc] -1\nn. 例子\n(高 1/2)'.encode()
    second = '[计] A & B'.encode()
    with zipfile.ZipFile(path, 'w') as z:
        z.writestr('test.ifo', 'wordcount=2\nsametypesequence=m\n')
        z.writestr('test.idx', b'example\0' + struct.pack('>II', 0, len(first)) +
                   b'x & y\0' + struct.pack('>II', len(first), len(second)))
        z.writestr('test.dict', first + second)
    xml = subprocess.check_output([sys.executable, 'convert.py', path])
    result = subprocess.check_output(['xsltproc', 'OtherResources/Entry.xsl', '-'], input=xml)
    a, b = ET.fromstring(result)
    assert a.find('.//*[@class="pos"]').text == 'noun'
    assert a.find('.//*[@class="sense"]').text == '例子'
    assert a.find('.//*[@class="rank"]').text == '(高 1/2)'
    assert 'abc' in a.find('.//*[@class="ipa"]').text
    assert 'A & B' in ''.join(b.itertext()) and b.find('.//*[@class="ipa"]') is None
    sys.stdout.buffer.write(xml)
