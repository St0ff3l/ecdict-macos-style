"""Convert ECDICT 1.0.28 StarDict (plain text, 32-bit offsets) to Apple XML."""
import html
import re
import struct
import sys
import zipfile

with zipfile.ZipFile(sys.argv[1]) as archive:
    base, = [n[:-4] for n in archive.namelist() if n.endswith('.ifo')]
    info = dict(line.split('=', 1) for line in archive.read(base + '.ifo').decode().splitlines() if '=' in line)
    if info['sametypesequence'] != 'm' or info.get('idxoffsetbits', '32') != '32':
        raise ValueError('Expected plain text StarDict with 32-bit offsets')
    idx = archive.read(base + '.idx')
    data = archive.read(base + '.dict')

controls = re.compile('[\x00-\x1f\ufffe\uffff]')


def escape(raw):
    return html.escape(controls.sub(' ', raw.decode()))


print('<d:dictionary xmlns="http://www.w3.org/1999/xhtml" xmlns:d="http://www.apple.com/DTDs/DictionaryService-1.0.rng">')
pos = 0
for i in range(int(info['wordcount'])):
    end = idx.index(b'\0', pos)
    word = escape(idx[pos:end]).strip()
    start, size = struct.unpack_from('>II', idx, end + 1)
    pos = end + 9
    if not word or start + size > len(data):
        raise ValueError(f'Invalid record {i}')
    body = '<br/>'.join(escape(line) for line in data[start:start + size].splitlines())
    print(f'<d:entry id="e{i}" d:title="{word}"><d:index d:value="{word}"/><h1>{word}</h1><div>{body}</div></d:entry>')
if pos != len(idx):
    raise ValueError('Unexpected trailing index records')
print('</d:dictionary>')
