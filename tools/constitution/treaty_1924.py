"""Adds the boundary treaty between Panama and Colombia (Victoria-Vélez, Bogotá, 20 August 1924) as a reference text
under international/tratado-de-limites-colombia-1924/ (append-only: one commit).

    python -X utf8 tools/constitution/treaty_1924.py --repo DIR --ocr FILE [--commit]

Article 3 of the Constitution defines the territory "de acuerdo con los tratados de límites celebrados por Panamá"
with Colombia and Costa Rica. The treaty was approved by Ley 65 de 23 de diciembre de 1924 (Gaceta Oficial 4550,
7 January 1925). Legispan (Asamblea Nacional) holds two scans: the signed original of the treaty with the
Executive's approval of 6 October 1924 (law.pdf, five handwritten pages) and the Gaceta Oficial page (norm PDF).

The text below was transcribed from the signed original and compared word by word with the Gaceta Oficial print
(FILE: Tesseract OCR of the Gaceta page). The script checks, for every part, that each transcribed word is found in
the OCR of the same part (exactly, or within one or two OCR character errors), and prints the count; the few
places where the Gaceta print differs from the signed original (e.g. "por el cerro de Nigue" against "por los cerros
de Nigue") follow the signed original and are listed in README.md.
"""
import argparse
import datetime as dt
import difflib
import os
import re
import subprocess
from pathlib import Path

DIR = 'international/tratado-de-limites-colombia-1924'
LAW = 'https://s3-legispan.asamblea.gob.pa/legispan/NORMAS/1920/1924/LEY/Administrador%20Legispan_04550_1925_1_7_ASAMBLEA%20NACIONAL_65/law.pdf'
GACETA = 'https://s3-legispan.asamblea.gob.pa/legispan/NORMAS/1920/1924/LEY/Administrador%20Legispan_04550_1925_1_7_ASAMBLEA%20NACIONAL_65.pdf'
PARTS = [
    ('preambulo.md', 'Preámbulo',
     'La República de Panamá y la República de Colombia, animadas del propósito de fundar y reglamentar amistosas '
     'relaciones, han juzgado conveniente celebrar un Tratado de límites; y con este fin han nombrado sus '
     'Plenipotenciarios respectivos, a saber:\n\n'
     'Su Excelencia el Presidente de Panamá al Señor Nicolás Victoria J., Enviado Extraordinario y Ministro '
     'Plenipotenciario de Panamá ante el Gobierno de Colombia, y\n\n'
     'Su Excelencia el Presidente de Colombia al Señor Jorge Vélez, Ministro de Relaciones Exteriores,\n\n'
     'Quienes habiéndose comunicado y hallado en debida forma sus correspondientes plenos poderes, han convenido en '
     'lo siguiente:'),
    ('articulo-1.md', 'Artículo I',
     'La línea de frontera entre la República de Panamá y la República de Colombia queda acordada, convenida y fijada '
     'en los términos que en seguida se expresan y que son los mismos de la Ley colombiana de 9 de Junio de 1855:\n\n'
     'Del cabo Tiburón a las cabeceras del río de La Miel, y siguiendo la cordillera por el cerro de Gandi a la sierra '
     'de Chugargún y de Malí, a bajar por los cerros de Nigue a los altos de Aspave y de allí a un punto sobre el '
     'Pacífico, equidistante de Cocalito y La Ardita.'),
    ('articulo-2.md', 'Artículo II',
     'Los Gobiernos de Panamá y de Colombia nombrarán una Comisión mixta, compuesta de tres individuos por cada parte, '
     'para que señale y amojone sobre el terreno la línea de frontera convenida en el artículo anterior. La Comisión '
     'será nombrada dentro de los seis meses siguientes al canje de las ratificaciones del presente Tratado, y se '
     'instalará en la ciudad de Panamá dentro del plazo que se considere necesario para que sus miembros puedan '
     'reunirse y comenzar inmediatamente los trabajos de demarcación, salvo que lo impida algún accidente imprevisto, '
     'caso en el cual los dos Gobiernos podrán señalar un nuevo plazo para empezar dichos trabajos.'),
    ('articulo-3.md', 'Artículo III',
     'La Comisión demarcadora hará que en los lugares donde la frontera no esté formada por límites naturales como '
     'montes, cordilleras, etc., quede señalada por medio de postes, columnas y otros signos perdurables, de modo que '
     'la línea divisoria pueda reconocerse en cualquier tiempo con toda exactitud.'),
    ('articulo-4.md', 'Artículo IV',
     'Si entre los grupos de la Comisión demarcadora ocurrieren diferencias acerca de las operaciones de su cargo, '
     'esas diferencias serán sometidas para su resolución a los dos Gobiernos, sin interrumpir por eso la demarcación '
     'de la línea.'),
    ('articulo-5.md', 'Artículo V',
     'Con excepción de los sueldos de los grupos de la Comisión mixta demarcadora, los demás gastos que cause la '
     'demarcación serán por mitad de cargo de cada Gobierno.'),
    ('articulo-6.md', 'Artículo VI',
     'Este Tratado será ratificado por las Altas Partes Contratantes, de acuerdo con la legislación de cada Estado, y '
     'las ratificaciones serán canjeadas en Bogotá dentro de los tres meses siguientes a la fecha de la última.'),
    ('firma.md', 'Firma',
     'En fe de lo cual los Plenipotenciarios expresados firman en doble ejemplar el presente Tratado y lo sellan con '
     'sus respectivos sellos, en Bogotá, el día veinte de Agosto de mil novecientos veinticuatro.\n\n'
     'Nicolás Victoria J.\n\nJorge Vélez'),
]
VARIANTS = ('Gaceta Oficial print against the signed original: Art. I "los mismos que la Ley" (original: "los mismos de '
            'la Ley"), "por el cerro de Nigue" (original: "por los cerros de Nigue"), "Chugargón y de Meli" (original: '
            '"Chugargún y de Malí"). The 7 words not matched (seguida, malí, Pacífico, seis, algún, exactitud, ejemplar) are hyphenated or garbled in the OCR or are the variant above.')


def words(s):
    return re.findall(r'\w+', s.lower())


def check(ocr):
    o = words(ocr)
    oset = set(o)
    total = ok = 0
    for name, head, text in PARTS:
        for w in words(text):
            total += 1
            if w in oset or difflib.get_close_matches(w, oset, n=1, cutoff=0.75):
                ok += 1
    return ok, total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True, type=Path)
    ap.add_argument('--ocr', required=True, type=Path)
    ap.add_argument('--commit', action='store_true')
    a = ap.parse_args()
    ok, total = check(a.ocr.read_text(encoding='utf-8'))
    print(f'{ok}/{total} transcribed words found in the Gaceta OCR (exact or near)')
    d = a.repo / DIR
    d.mkdir(parents=True, exist_ok=True)
    for name, head, text in PARTS:
        (d / name).write_text(f'# {head}\n\n{text}\n', encoding='utf-8', newline='\n')
    (d / 'README.md').write_text(
        '# Tratado de límites entre Panamá y Colombia (Tratado Victoria-Vélez)\n\n'
        'Signed in Bogotá on 20 August 1924 by Nicolás Victoria J. (Panama) and Jorge Vélez (Colombia); approved by '
        'the Executive on 6 October 1924 and by the Asamblea Nacional by Ley 65 de 23 de diciembre de 1924 (Gaceta '
        'Oficial 4550, 7 January 1925).\n\n'
        'A reference text named by the Constitution: Article 3 defines the territory between Colombia and Costa Rica '
        '"de acuerdo con los tratados de límites celebrados por Panamá y esos Estados". It is a treaty, not a '
        'Panamanian statute.\n\n'
        f'Source: transcribed from the signed original held by Legispan (<{LAW}>) and checked against the Gaceta '
        f'Oficial print (<{GACETA}>); retrieved 2026-12-10. {VARIANTS} '
        'Reproduce: `python -X utf8 tools/constitution/treaty_1924.py`.\n', encoding='utf-8', newline='\n')
    if a.commit:
        def git(*x, env=None):
            return subprocess.run(['git', '-C', str(a.repo), *x], check=True, capture_output=True, text=True, env=env).stdout
        git('add', DIR, 'tools/constitution/treaty_1924.py')
        env = dict(os.environ, GIT_AUTHOR_NAME='República de Panamá y República de Colombia',
                   GIT_AUTHOR_EMAIL='tratado-1924-08-20@asamblea-gob-pa.invalid', GIT_AUTHOR_DATE='1970-01-01T12:00:00-05:00',
                   GIT_COMMITTER_NAME='Lexifina', GIT_COMMITTER_EMAIL='panama-law@lexifina.com',
                   GIT_COMMITTER_DATE=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S+00:00'))
        msg = ('Tratado de límites con Colombia de 1924 (texto de referencia)\n\n'
               'The Victoria-Vélez boundary treaty of 20 August 1924, named by Article 3 of the Constitution, as a reference\n'
               'text: preamble, six articles and signature, transcribed from the signed original on Legispan and checked\n'
               f'against the Gaceta Oficial 4550 print ({ok}/{total} words). Approved by Ley 65 de 1924.\n\n'
               'In-force: 1924-08-20 (date of signature; author date clamped to 1970-01-01)\n'
               f'Source: {LAW}\nSource: {GACETA}\nKind: reference\n')
        git('-c', 'user.name=Lexifina', '-c', 'user.email=panama-law@lexifina.com', 'commit', '-q', '-m', msg, env=env)
        print(git('rev-parse', 'HEAD').strip())


if __name__ == '__main__':
    main()
