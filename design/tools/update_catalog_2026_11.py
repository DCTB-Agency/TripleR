"""Productupdate november 2026 (feedback Triple R): eenmalig toegepast op data/products.json.

- SS104 en SS12PF20 weg; SS102/SS103 worden SU102/SU103 (roestvast staal, gegevens van oilcleaner.eu / TRIS)
- TR-serie (AL100 tot AL400) terug, op de druklijn (TR-2019-ENGLISH.pdf p.2; foto's triple-rrr.com.br en oilcleaner.eu)
- Menu/categorieën: water + lucht samen, vulpomp bij offline
- Foto per BU-model (triple-rrr.com.br)
"""
import json
d = json.load(open('data/products.json', encoding='utf-8'))
P = d['products']

d['cats'] = [
    dict(id='water', n='Water- en luchtfiltratie', s='Vacuümdrogers, olie-waterafscheiders en ontluchters.'),
    dict(id='lagedruk', n='Bypassfiltratie bij lage druk', s='Filterhuizen voor smeersystemen en filterinstallaties tot enkele bar.'),
    dict(id='druk', n='Filtratie op de druklijn', s='Bypassfilters die u aansluit op een bestaande drukleiding. Geen pomp of motor nodig.'),
    dict(id='offline', n='Offlinefiltratie met eigen pomp', s='Zelfaanzuigende units met motor-pompgroep: stationair, aan de wand of mobiel.'),
    dict(id='elementen', n='Filterelementen', s='Vervangelementen en voorfilters voor alle Triple R-systemen.'),
]
S = d['series']
S['quicktoron']['cat'] = 'water'
S['vp']['cat'] = 'offline'
S['bu']['img'] = 'bu100e.png'
S['ss']['s'] = 'Stalen filterhuizen met 5 of 6 elementen, voor hoge debieten.'
new_series = {}
for k, v in S.items():
    if k == 'ss':
        new_series['su'] = dict(n='SU-serie', cat='lagedruk', img='su102.png', pdf=None, s='Roestvaststalen bypassfilterhuizen met 2 of 3 elementen, op de bestaande druk.')
    new_series[k] = v
    if k == 'hp':
        new_series['tr'] = dict(n='TR-serie', cat='druk', img='al100.png', pdf='TR-2019-ENGLISH.pdf', s='Aluminium bypassfilters met 1 tot 4 elementen, voor systemen tot 6 bar.')
d['series'] = new_series

IMG = {'bu30e': 'bu30e.png', 'bu100e': 'bu100e.png', 'bu100ew': 'bu100e.png', 'bu200e': 'bu200e.png', 'bu200ew': 'bu200e.png', 'bu300e': 'bu300e.png', 'bu300ew': 'bu300e.png'}
for p in P:
    if p['id'] in IMG:
        p['img'] = IMG[p['id']]
    if p['series'] == 'vp':
        p['cat'] = 'offline'
    if p['series'] == 'quicktoron':
        p['cat'] = 'water'
    p['also'] = [a for a in p.get('also', []) if a != 'vullen']


def base(**k):
    p = dict(id=None, series=None, n=None, art=None, old=None, s=None, specs=[], fluid=[], version=['stationair'], vol=None, volGrey=None, flow=None,
             elements=[], fits=[], page=2, confirm=[], img=None, cat=None, pdf=None, also=[], hidden=False)
    p.update(k)
    return p


EL100 = ['m100', 'e100', 'x100', 'd100', 'we100']
SU = [
    base(id='su102', series='su', n='SU102', art='TR0100402', old='TR-11200', cat='lagedruk', img='su102.png',
         s='Roestvaststalen bypassfilterhuis met 2 elementen, aangesloten op de bestaande druk tot 6 bar.',
         specs=[['Debiet', '4,0 l/min'], ['Max. druk', '6 bar'], ['Max. viscositeit', '180 cSt bij 40 °C'], ['Aansluiting in/uit', '1/2" x 1/2"'],
                ['Elementen', '2 × 100-formaat'], ['Olievolume', 'tot 1.200 l'], ['Gewicht', '8 kg'], ['Afmetingen', '23 x 60 cm'], ['Materiaal', 'roestvast staal']],
         fluid=['hyd', 'lube', 'eng'], version=['stationair', 'wand'], vol=[600, 1200], flow=4.0, elements=EL100,
         confirm=['Bron: oilcleaner.eu (TRIS), geen datasheet van Triple R Europe', 'Max. druk: 6 bar in de specificaties, 5 bar in de tekst']),
    base(id='su103', series='su', n='SU103', art='TR0100502', old='TR-11300', cat='lagedruk', img='su103.png',
         s='Roestvaststalen bypassfilterhuis met 3 elementen, aangesloten op de bestaande druk tot 5 bar.',
         specs=[['Debiet', '6,0 l/min'], ['Max. druk', '5 bar'], ['Max. viscositeit', '180 cSt bij 40 °C'], ['Aansluiting in/uit', '1/2" x 1/2"'],
                ['Elementen', '3 × 100-formaat'], ['Olievolume', 'tot 1.800 l'], ['Gewicht', '12 kg'], ['Afmetingen', '23 x 74 cm'], ['Materiaal', 'roestvast staal']],
         fluid=['hyd', 'lube', 'eng'], version=['stationair', 'wand'], vol=[1200, 1800], flow=6.0, elements=EL100,
         confirm=['Bron: oilcleaner.eu (TRIS), geen datasheet van Triple R Europe']),
]
TR = []
for id, art, n, vol, flow, kg in [('al100', 'TR-10450', 1, 45, 0.5, 5.5), ('al200', 'TR-121048', 2, 100, 1.0, 12), ('al300', 'TR-121049', 3, 150, 1.5, 18), ('al400', 'TR-121051', 4, 200, 2.0, 25)]:
    f = lambda x: f'{x:.1f}'.replace('.', ',')
    TR.append(base(id=id, series='tr', n=id.upper(), art=art, cat='druk', img=f'{id}.png', pdf='TR-2019-ENGLISH.pdf',
                   s=f'Aluminium bypassfilter met {n} element{"en" if n > 1 else ""}, voor motorolie en systemen tot 6 bar.',
                   specs=[['Max. druk', '6 bar'], ['Motorolievolume', f'< {vol} l'], ['Max. debiet', f'< {f(flow)} l/min'], ['Aansluiting in/uit', '1/4" x 3/8" BSPT'],
                          ['Elementen', f'{n} × E100, X100 of D100'], ['Gewicht', f'{f(kg) if kg % 1 else int(kg)} kg']],
                   fluid=['eng', 'lube', 'hyd'], vol=[0, vol], flow=flow, elements=['e100', 'x100', 'd100'],
                   confirm=[] if id == 'al100' else ['TRIS vermeldt voor hydrauliek een hoger debiet en olievolume; datasheet TR-2019 gaat uit van motorolie']))

out = []
for p in P:
    if p['id'] in ('ss102', 'ss103', 'ss104', 'ss12pf20'):
        if p['id'] == 'ss102':
            out += SU
        continue
    out.append(p)
    if p['id'] == 'al100-hp':
        out += TR
REN = {'ss102': 'su102', 'ss103': 'su103'}
for p in out:
    p['fits'] = [REN.get(x, x) for x in p['fits'] if x not in ('ss104', 'ss12pf20')]
    if p['id'] in ('e100', 'x100', 'd100'):
        p['fits'] += [x for x in ('al100', 'al200', 'al300', 'al400') if x not in p['fits']]
    p['specs'] = [[k, v.replace('SU/SS102, SU/SS103', 'SU102, SU103').replace('SS102', 'SU102').replace('SS103', 'SU103')] for k, v in p['specs']]
d['products'] = out
json.dump(d, open('data/products.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out), 'producten')
