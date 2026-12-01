"""Relevé du calendrier des publications (Yahoo Finance), lancé chaque nuit par .github/workflows/site.yml.

Pour chaque valeur de contenu/agenda.py : date des prochains résultats (confirmée ou estimée, avant ouverture ou après
clôture), date de détachement et date de paiement du dividende. Écrit donnees/agenda.json ; sort en erreur si Yahoo
ne répond pour aucune valeur (le workflow reprend alors le relevé de la veille sur la branche « donnees »).
"""
import json, sys, datetime as dt
from pathlib import Path
from zoneinfo import ZoneInfo
ICI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI/'contenu'))
from agenda import VALEURS
import yfinance as yf

SORTIE = ICI/'donnees'/'agenda.json'

def _date(x):
    """epoch, date, datetime ou Timestamp → 'AAAA-MM-JJ' (None sinon)"""
    if x is None: return None
    try:
        if isinstance(x, (int, float)): return dt.datetime.fromtimestamp(x, dt.timezone.utc).date().isoformat()
        if hasattr(x, 'date'): x = x.date() if callable(x.date) else x
        return x.isoformat()[:10]
    except Exception:
        return None

def _moment(ts, tz):
    """heure de publication dans le fuseau de la place : avant l'ouverture, pendant la séance ou après la clôture"""
    try:
        h = dt.datetime.fromtimestamp(ts, ZoneInfo(tz or 'America/New_York'))
    except Exception:
        return None, None
    if h.hour == 0 and h.minute == 0: return None, None          # heure inconnue
    m = h.hour + h.minute/60
    return h.date().isoformat(), ('avant' if m < 9.5 else 'apres' if m >= 16 else 'seance')

def releve(nom, t):
    tk = yf.Ticker(t); out = {'nom': nom}
    info = {}
    try: info = tk.info or {}
    except Exception as e: print(f"  {t} : info indisponible ({e})")
    cal = {}
    try: cal = tk.calendar or {}
    except Exception as e: print(f"  {t} : calendrier indisponible ({e})")
    tz = info.get('exchangeTimezoneName')
    # résultats : fenêtre annoncée par Yahoo (début = fin quand la date est connue)
    deb, fin = info.get('earningsTimestampStart') or info.get('earningsTimestamp'), info.get('earningsTimestampEnd')
    est = bool(info.get('isEarningsDateEstimate', False))
    res = None
    if deb:
        jour, moment = _moment(deb, tz)
        if jour:
            res = {'date': jour, 'moment': None if est else moment, 'estimee': est}
            if fin and _date(fin) and _date(fin) != jour: res['jusqua'] = _date(fin)
        else:
            res = {'date': _date(deb), 'moment': None, 'estimee': est}
    elif cal.get('Earnings Date'):
        ds = [_date(d) for d in cal['Earnings Date'] if _date(d)]
        if ds: res = {'date': ds[0], 'moment': None, 'estimee': len(ds) > 1, **({'jusqua': ds[-1]} if len(ds) > 1 else {})}
    if res: out['resultats'] = res
    # dividende : détachement (ex-date) et versement
    det = _date(info.get('exDividendDate')) or _date(cal.get('Ex-Dividend Date'))
    pai = _date(info.get('dividendDate')) or _date(cal.get('Dividend Date'))
    if det: out['detachement'] = det
    if pai: out['paiement'] = pai
    if info.get('lastDividendValue'): out['dernier_dividende'] = info['lastDividendValue']
    if info.get('currency'): out['devise'] = info['currency']
    return out

def main():
    valeurs, ok = {}, 0
    for nom, t, place in VALEURS:
        try:
            v = releve(nom, t)
        except Exception as e:
            print(f"  {t} : échec ({e})"); continue
        valeurs[t] = v
        if any(k in v for k in ('resultats', 'detachement', 'paiement')): ok += 1
        print(f"  {t:10s} {v.get('resultats', {}).get('date', '—')}  détachement {v.get('detachement', '—')}  paiement {v.get('paiement', '—')}")
    print(f"agenda : {ok} valeurs sur {len(VALEURS)} avec au moins une date")
    if not ok: sys.exit(1)
    SORTIE.parent.mkdir(exist_ok=True)
    json.dump({'maj': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'), 'valeurs': valeurs},
              open(SORTIE, 'w'), ensure_ascii=False, separators=(',', ':'))

if __name__ == '__main__':
    main()
