"""Recreate the constitution status notes added to this repo (stdlib only).

    python tools/constitution/append.py            # writes constitucion/notes.json and the README line, checks sources

What it does:
  * writes `constitucion/notes.json`: provisions of the Constitución Política that are spent by their own terms
    (Artículo 327, transitional rules of Acto Legislativo 1 de 2004), each with the official record that confirms
    the event or date;
  * checks, against the Legispan record of the Asamblea Nacional (public search API), that the text of Acto
    Legislativo 1 de 2004 contains the wording each entry relies on ("primero de julio de 2009", "30 de junio de
    2009", "empezará a regir desde su publicación") and that it was promulgated in Gaceta Oficial No. 25113;
  * appends one line about notes.json to `constitucion/README.md` (once).
The commit is made by hand with Kind: documentation; see the commit message for the identity and dates used.
"""
import json
import re
import unicodedata
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
API = 'https://legispan.asamblea.gob.pa/api/search/norm/'
AL2004 = 'd8799c78-699f-465f-83d8-7f886816de61'
LEY67 = '9e114c79-1fdd-4f86-9a77-7a93f9f58941'
SRC = lambda i: 'https://legispan.asamblea.gob.pa/norms/' + i

NOTES = {
    "status": [
        {"provision": "Artículo 327, numeral 2", "state": "spent",
         "by": "Acto Legislativo 1 de 2004, own terms (changes to the start and end of the ordinary legislative "
               "sessions take effect from 1 July 2009)",
         "date": "2009-07-01", "source": SRC(AL2004),
         "basis": "own terms; fixed date 2009-07-01 has passed"},
        {"provision": "Artículo 327, numeral 4, first sentence", "state": "spent",
         "by": "Ley 67 de 2008, que desarrolla la Jurisdicción de Cuentas (Gaceta Oficial No. 26169 de 2008-11-20), "
               "in force from 2009-01-15 by its own clause (held in leyes/2008/0067-desarrolla-jurisdiccion-cuentas-reforma-ley-32/)",
         "date": "2009-01-15", "source": SRC(LEY67),
         "basis": "own terms (existing rules on the jurisdicción de cuentas continue until the law regulating the "
                  "Tribunal de Cuentas is issued and in force); event confirmed by Legispan, Asamblea Nacional"},
        {"provision": "Artículo 327, numeral 5", "state": "spent",
         "by": "Acto Legislativo 1 de 2004, own terms (officials elected for 2004-2009 end their term on 30 June 2009)",
         "date": "2009-06-30", "source": SRC(AL2004),
         "basis": "own terms; fixed date 2009-06-30 has passed"},
        {"provision": "Artículo 327, numeral 7", "state": "spent",
         "by": "Publication of Acto Legislativo 1 de 2004 in Gaceta Oficial No. 25113 de 2004-08-11",
         "date": "2004-08-11", "source": SRC(AL2004),
         "basis": "own terms (the Acto Legislativo takes effect on its publication in the Gaceta Oficial); "
                  "event confirmed by Legispan, Asamblea Nacional"},
    ],
    "notes": [],
}
LINE = ('- `notes.json`: provisions spent by their own terms (Artículo 327, numerales 2, 4 first sentence, 5 and 7), '
        'each with the official record that confirms the event or date.')


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'\s+', ' ', s)


def record(i):
    req = urllib.request.Request(API + i, headers={'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json'})
    return json.load(urllib.request.urlopen(req, timeout=120))


def main():
    al = record(AL2004)
    text = norm(al.get('content') or '')
    need = ['primero de julio de 2009', '30 de junio de 2009', 'empezara a regir desde su publicacion']
    ok = [p in text for p in need]
    assert all(ok), ok
    assert al['promulgation']['number'] == '25113' and al['promulgation']['publishedAt'][:10] == '2004-08-11'
    l67 = record(LEY67)
    assert l67['promulgation']['number'] == '26169'
    print(f'{sum(ok) + 2}/{len(need) + 2} source checks match')
    (ROOT / 'constitucion' / 'notes.json').write_text(json.dumps(NOTES, ensure_ascii=False, indent=2) + '\n',
                                                     'utf-8', newline='\n')
    readme = ROOT / 'constitucion' / 'README.md'
    s = readme.read_text('utf-8')
    if LINE not in s:
        readme.write_text(s.rstrip('\n') + '\n\n' + LINE + '\n', 'utf-8', newline='\n')


if __name__ == '__main__':
    main()
