# Estructura / Structure

| Carpeta | Contenido |
| --- | --- |
| `constitucion/` | La Constitución Política de la República de Panamá (Texto Único de 2004, edición de 2024) |
| `codigos/<codigo>/` | Códigos: `codigos/codigo-penal/`, `codigos/codigo-procesal-penal/`, `codigos/codigo-del-trabajo/`, ... |
| `leyes/<año>/<NNNN>-<objeto>/` | Leyes de la Asamblea Nacional, por año y número, p. ej. `leyes/2011/0003-regula-participacion-padres-familia-acudientes-proceso/` |
| `decretos-ley/<año>/…`, `decretos-de-gabinete/<año>/…` | Decretos Leyes y Decretos de Gabinete |
| `decretos-ejecutivos/<año>/…`, `decretos/<año>/…`, `reglamentos/<año>/…` | Decretos Ejecutivos, Decretos y Reglamentos del Órgano Ejecutivo |
| `actos-legislativos/<año>/…`, `textos-unicos/<año>/…` | Actos legislativos (reformas constitucionales) y Textos Únicos |

Cada carpeta de norma tiene un archivo por artículo (`art-012.md` es el artículo 12; `art-012-a.md` el 12-A),
`encabezado.md` (lo anterior al artículo 1), `firma.md` (la fórmula de cierre y las firmas) y un `README.md`. Un
instrumento aprobado con numeración propia (un convenio, un reglamento anexo) queda en `anexo-1/`, `anexo-2/`, …. Una
norma sin artículos queda en `texto.md`. Ninguna carpeta tiene más de 1.000 entradas.

## Fechas / Dates

Each norm is one commit, as promulgated, dated 12:00 America/Panama on the day it took effect, repeated in its
`In-force:` trailer; `In-force-basis:` quotes the norm's own entry-into-force clause, counted from its promulgation in
the Gaceta Oficial (`Published:`). A norm with no such clause takes effect on its promulgation, the default rule of the Constitution (art. 173: "Toda Ley será promulgada dentro de los seis días hábiles que siguen al de su sanción y comenzará a regir desde su promulgación, salvo que ella misma establezca que rige a partir de una fecha posterior"); it is dated to its promulgation in the Gaceta Oficial (`Published:`, the Gaceta date Legispan records), and `In-force-basis:` says so. A clause the scripts cannot read is treated the same way and quoted in `In-force-basis:`. A norm with neither a clause nor a Gaceta date is held, not guessed.
Norms in force before 1970 are stamped 1970-01-01, with the real day in the subject and the `In-force:` trailer. No
date in this repository is the day we downloaded anything.

## Fuentes / Sources

Legispan (Asamblea Nacional de Panamá): the text it extracts from each norm's PDF. Text read from a scan's own OCR
layer carries `Text-source: publisher OCR`. Norms Legispan holds only as scans are read by our own OCR (Tesseract or Surya, run locally, uncorrected) and say so in `Text-source:` and in their README; such a text is kept only when the norm's own heading and article chain are found.
Where no official text of a code is at hand, a consolidated text from a secondary source (Justia Panamá; the Órgano Judicial CENDOJ editions) is used, marked `Source-status: secondary`, dated to the newest amending norm it cites; the record of that code starts there. The Constitution, the Código Penal, the Código
Procesal Penal and the Código del Trabajo come from the editions named in README.md.

## Ahora / Now

2155 norms: decretos 2, decretos-de-gabinete 9, decretos-ejecutivos 48, leyes 2089, textos-unicos 7; 7 codes. 1355 added by the runner (261 with the publisher's OCR layer; 634 with later amending norms listed in their README); 1917-06-18 to 2026-10-16.
