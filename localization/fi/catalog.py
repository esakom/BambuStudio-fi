#!/usr/bin/env python3
"""Contextual Finnish translation batches and deterministic quality reports.

No network calls. Never replaces an existing translation unless --replace is
explicitly requested. English/context/Swedish travel together in review batches.
"""
import argparse
from collections import Counter
import copy
import gettext
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

import polib

ROOT = Path(__file__).resolve().parents[2]
POT = ROOT / 'bbl/i18n/BambuStudio.pot'
PO = ROOT / 'bbl/i18n/fi/BambuStudio_fi.po'
SV = ROOT / 'bbl/i18n/sv/BambuStudio_sv.po'
MO = ROOT / 'resources/i18n/fi/BambuStudio.mo'
REPORT = ROOT / 'localization/fi/reports'
TOKEN = re.compile(
    r'%%|%\d+%|%(?! [A-Za-z]{2})(?:\d+\$)?[-+#0 ]*(?:\d+|\*)?(?:\.(?:\d+|\*))?'
    r'(?:hh|ll|[hljztL])?[diuoxXfFeEgGaAcspn]|\{\{[^{}]*\}\}|\{[^{}]*\}'
)
TAG = re.compile(r'</?[A-Za-z][^<>]*>')
URL = re.compile(r'https?://[^\s<>"\)]+')
TERMS = {
    'filament': r'filament', 'nozzle': r'suut', 'layer height': r'kerroskorkeu|kerro(?:ksen|sten) korke',
    'flow ratio': r'virtausker', 'retraction': r'takaisinve',
    'prime tower': r'pohjustustorn', 'ironing': r'sility',
    'wall loops': r'seinäm', 'sparse infill': r'harv',
}


def key(e):
    return e.msgctxt or '', e.msgid


def entry_id(e):
    return hashlib.sha256(('\x04'.join(key(e))).encode()).hexdigest()[:16]


def translation_hash(values):
    return hashlib.sha256(json.dumps(values, ensure_ascii=False).encode()).hexdigest()


def read(path):
    if not path.is_file():
        raise SystemExit(f'Missing catalog: {path}')
    return polib.pofile(str(path), check_for_duplicates=True)


def load_json(text):
    def unique(pairs):
        result = {}
        for k, v in pairs:
            if k in result:
                raise ValueError(f'Duplicate JSON key: {k}')
            result[k] = v
        return result
    return json.loads(text, object_pairs_hook=unique)


def forms(e):
    return list(e.msgstr_plural.values()) if e.msgid_plural else [e.msgstr]


def structural(source, target):
    errors = []
    # Preserve order as well: swapping unnumbered printf arguments is unsafe.
    if TOKEN.findall(source) != TOKEN.findall(target):
        errors.append('format-tokens')
    if TAG.findall(source) != TAG.findall(target):
        errors.append('markup')
    if Counter(u.rstrip('.,') for u in URL.findall(source)) != Counter(u.rstrip('.,') for u in URL.findall(target)):
        errors.append('links')
    if source.count('\n') != target.count('\n'):
        errors.append('newlines')
    if source.count('\t') != target.count('\t'):
        errors.append('tabs')
    # XML entities and escaped && are not accelerator markers.
    def mnemonics(s):
        return len(re.findall(r'&(?!&|\s|#?\w+;)', s.replace('&&', '')))
    # This exact source is explanatory wxStaticText in CreatePresetsDialog,
    # not an action label; its unspaced ampersand is an English conjunction.
    source_mnemonics = source.replace('filament&process presets', 'filament and process presets')
    if mnemonics(source_mnemonics) != mnemonics(target):
        errors.append('accelerators')
    return errors


def init():
    if PO.exists():
        raise SystemExit('Refusing to overwrite an existing Finnish catalog')
    p = copy.deepcopy(read(POT))
    p.header = 'Finnish translation of Bambu Studio.\nDistributed under the same license as Bambu Studio.'
    p.metadata.update({
        'Project-Id-Version': 'Bambu Studio', 'Language': 'fi',
        'PO-Revision-Date': '2026-09-16 00:00+0300',
        'Last-Translator': 'Finnish localization contributors',
        'Language-Team': 'Finnish',
        'Content-Type': 'text/plain; charset=UTF-8',
        'Plural-Forms': 'nplurals=2; plural=(n != 1);',
    })
    p.metadata_is_fuzzy = False
    p.wrapwidth = 0
    PO.parent.mkdir(parents=True, exist_ok=True)
    p.save(str(PO))


def references():
    """Extract current references despite stale paths in upstream list.txt."""
    paths = sorted(set(str(p.relative_to(ROOT)) for directory in ('src/slic3r', 'src/libslic3r')
                       for pattern in ('*.cpp', '*.hpp')
                       for p in (ROOT / directory).rglob(pattern)))
    result = subprocess.run([
        'xgettext', '--keyword=L', '--keyword=_L', '--keyword=_u8L',
        '--keyword=L_CONTEXT:1,2c', '--keyword=_L_PLURAL:1,2', '--add-comments=TRN',
        '--from-code=UTF-8', '--no-wrap', '--boost', '--files-from=-', '--output=-',
    ], input='\n'.join(paths), text=True, cwd=ROOT, capture_output=True, check=True)
    p = polib.pofile(result.stdout)
    return {key(e): e for e in p}


def batch(args):
    p, s = read(PO), {key(e): e for e in read(SV)}
    refs = references() if args.references else {}
    result = []
    for index in range(args.start, min(args.end, len(p))):
        e = p[index]
        if args.untranslated and e.translated():
            continue
        r = refs.get(key(e), e)
        sw = s.get(key(e))
        result.append({'index': index, 'id': entry_id(e), 'english': e.msgid,
                       'plural': e.msgid_plural, 'context': e.msgctxt,
                       'comments': r.comment, 'references': r.occurrences,
                       'swedish': forms(sw) if sw else [], 'swedish_fuzzy': bool(sw and sw.fuzzy),
                       'finnish': forms(e),
                       'neighbors': [n.msgid for n in p[max(0,index-1):index+2] if n != e]})
    print(json.dumps(result, ensure_ascii=False, indent=2))


def apply(args):
    p = read(PO)
    lookup = {entry_id(e): e for e in p}
    # Entries must specify id, finnish (string or two plural forms), reviewer.
    changes = load_json(Path(args.file).read_text())
    if args.add_source:
        source_entries = {entry_id(e): e for e in references().values()}
        for change in changes:
            ident = change['id']
            if ident not in lookup:
                if ident not in source_entries:
                    raise SystemExit(f'Unknown current source entry: {ident}')
                entry = copy.deepcopy(source_entries[ident])
                p.append(entry)
                lookup[ident] = entry
    if isinstance(changes, dict):
        # Compact temporary batches use indices from the unchanged upstream POT.
        # Check the source identity before applying to the growing FI catalog.
        template = read(POT)
        records = []
        for index, value in changes.items():
            source = template[int(index)]
            if key(p[int(index)]) != key(source):
                raise SystemExit('Template/catalog order changed; regenerate contextual batch')
            records.append({'id': entry_id(source), 'finnish': value,
                            'reviewer': args.reviewer})
        changes = records
    seen = set()
    for change in changes:
        ident = change['id']
        if ident in seen or ident not in lookup:
            raise SystemExit(f'Duplicate or unknown entry id: {ident}')
        seen.add(ident)
        e = lookup[ident]
        if any(forms(e)) and not args.replace:
            raise SystemExit(f'Refusing to overwrite translated entry: {e.msgid}')
        values = change['finnish']
        values = [values] if isinstance(values, str) else values
        if len(values) != (2 if e.msgid_plural else 1) or not all(values):
            raise SystemExit(f'Missing translation/plural: {e.msgid}')
        for i, value in enumerate(values):
            errors = structural(e.msgid_plural if i else e.msgid, value)
            if errors:
                raise SystemExit(f'{errors}: {e.msgid}')
        if e.msgid_plural:
            e.msgstr_plural = dict(enumerate(values))
        else:
            e.msgstr = values[0]
        e.flags = [f for f in e.flags if f != 'fuzzy']
        e.tcomment = 'Finnish review: ' + change['reviewer']
    p.wrapwidth = 0
    p.save(str(PO))
    print(f'Applied {len(changes)} entries; existing translations preserved')


def validate(args):
    p, template = read(PO), read(POT)
    sv = {key(e): e for e in read(SV) if not e.obsolete}
    active = [e for e in p if not e.obsolete]
    keys = {key(e) for e in active}
    missing = [e.msgid for e in template if key(e) not in keys]
    current_source = references()
    source_missing = [e for k, e in current_source.items() if k not in keys]
    errors, candidates = [], []
    web_summary = {}
    web = json.loads(subprocess.check_output(['node', str(ROOT / 'localization/fi/web_catalog.mjs')], text=True))
    for system, languages in web.items():
        english, finnish, swedish = languages['en'], languages['fi'], languages['sv']
        absent = [k for k, text in english.items() if k not in finnish or (text and not finnish[k])]
        web_summary[system] = {'total': len(english), 'translated': len(english) - len(absent),
                               'missing': absent, 'swedish_matches': sum(k in swedish and bool(swedish[k]) for k in english)}
        for k, source in english.items():
            if k in absent:
                errors.append({'system': system, 'key': k, 'reason': 'missing-web-translation'})
                continue
            if system == 'device' and not source:
                base = re.sub(r'_(one|other)$', '', k)
                source = english.get(base, source)
            for problem in structural(source, finnish[k]):
                errors.append({'system': system, 'key': k, 'english': source,
                               'finnish': finnish[k], 'reason': problem})
        if system == 'device':
            for k, value in finnish.items():
                base = re.sub(r'_(one|other)$', '', k)
                if base != k:
                    if base not in english:
                        errors.append({'system': system, 'key': k, 'reason': 'unknown-plural-base'})
                    else:
                        for problem in structural(english[base], value):
                            errors.append({'system': system, 'key': k, 'reason': problem})
            web_summary[system]['supplementary_keys'] = [k for k in finnish if k not in english and not re.search(r'_(one|other)$', k)]
            web_summary[system]['plural_variants'] = sum(bool(re.search(r'_(one|other)$', k)) for k in finnish)
    if p.metadata.get('Plural-Forms') != 'nplurals=2; plural=(n != 1);':
        errors.append({'reason': 'Finnish plural header'})
    if p.metadata.get('Language') != 'fi':
        errors.append({'reason': 'Language header'})
    for e in active:
        if e.msgid_plural and set(e.msgstr_plural) != {0, 1}:
            errors.append({'english': e.msgid, 'reason': 'plural slots'})
        sw = sv.get(key(e))
        row = {'id': entry_id(e), 'english': e.msgid, 'context': e.msgctxt,
               'references': current_source.get(key(e), e).occurrences, 'swedish': forms(sw) if sw else [],
               'finnish': forms(e)}
        reasons = []
        for i, value in enumerate(forms(e)):
            if not value:
                continue
            source = e.msgid_plural if i else e.msgid
            for problem in structural(source, value):
                errors.append(dict(row, reason=problem))
            if source == value and re.search(r'[A-Za-z]{3}', source):
                reasons.append('identical-to-English (review brands/loanwords/units)')
            if re.search(r'\b(the|please|your|cannot|failed|settings)\b', URL.sub('', value), re.I):
                reasons.append('possible-English-remnant')
            for term, expected in TERMS.items():
                prose = re.sub(r'--[a-zA-Z][\w-]*', '', source)
                if re.search(r'\b' + term + r'\b', prose, re.I) and not re.search(expected, value, re.I):
                    reasons.append('glossary: ' + term)
            if len(source) > 30 and (len(value) < .45 * len(source) or len(value) > 2.2 * len(source)):
                reasons.append('unusual-English/Finnish-length')
            if sw and sw.translated():
                text = forms(sw)[min(i, len(forms(sw))-1)]
                if len(text) > 30 and (len(value) < .4 * len(text) or len(value) > 2.5 * len(text)):
                    reasons.append('unusual-Swedish/Finnish-length')
                if len(re.findall(r'[!?]', text)) != len(re.findall(r'[!?]', value)):
                    reasons.append('Swedish/Finnish-sentence-structure')
                for english, swedish, finnish in [('left', 'vänster', 'vasen|vasemm'),
                                                  ('right', 'höger', 'oikea|oikei'),
                                                  ('enable', 'aktiver', 'käytä|ota|käyttö|salli')]:
                    if re.search(r'\b' + english + r'\b', source, re.I) and re.search(swedish, text, re.I) and not re.search(finnish, value, re.I):
                        reasons.append('semantic-direction/action: ' + english)
        if reasons:
            candidates.append(dict(row, reasons=sorted(set(reasons))))
    decision_file = ROOT / 'localization/fi/review-decisions.json'
    decisions = load_json(decision_file.read_text()) if decision_file.exists() else {}
    pending, reviewed = [], []
    for candidate in candidates:
        decision = decisions.get(candidate['id'], {})
        if (decision.get('translation_sha256') == translation_hash(candidate['finnish'])
                and set(candidate['reasons']).issubset(decision.get('accepted_reasons', []))):
            reviewed.append(dict(candidate, rationale=decision['rationale']))
        else:
            pending.append(candidate)
    translated = sum(e.translated() for e in active)
    fuzzy = sum(e.fuzzy for e in active)
    untranslated = sum(not all(forms(e)) for e in active)
    summary = {'total': len(active), 'translated_nonfuzzy': translated,
               'coverage_percent': round(100 * translated / len(active), 4),
               'untranslated': untranslated, 'fuzzy': fuzzy,
               'obsolete': sum(e.obsolete for e in p), 'missing_template_entries': len(missing),
               'extracted_source_entries': len(current_source),
               'missing_extracted_source_entries': len(source_missing),
               'swedish_matches': sum(key(e) in sv for e in active),
               'swedish_translated_matches': sum(key(e) in sv and sv[key(e)].translated() for e in active),
               'errors': len(errors), 'review_candidates': len(pending), 'reviewed_candidates': len(reviewed)}
    REPORT.mkdir(parents=True, exist_ok=True)
    report = {'summary': summary, 'web': web_summary, 'errors': errors, 'review_candidates': pending,
              'reviewed_candidates': reviewed,
              'missing_template_entries': missing,
              'missing_extracted_source_entries': [dict(id=entry_id(e), english=e.msgid, references=e.occurrences)
                                                   for e in source_missing],
              'untranslated': [dict(id=entry_id(e), english=e.msgid) for e in active if not all(forms(e))]}
    (REPORT / 'coverage.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    lines = ['# Finnish translation validation', '', '| Metric | Count |', '|---|---:|']
    lines += [f'| {k} | {v} |' for k, v in summary.items()]
    lines += ['', 'Native counts above; separate web catalogs:', '']
    lines += [f'- {name}: {counts["translated"]}/{counts["total"]}; missing: {len(counts["missing"])}'
              for name, counts in web_summary.items()]
    lines += ['',
              'Structural/terminology heuristics flag candidates; they do not prove semantic correctness.',
              'See coverage.json for English/Swedish/Finnish comparisons and untranslated entries.', '']
    (REPORT / 'COVERAGE.md').write_text('\n'.join(lines))
    print(json.dumps(summary, indent=2))
    MO.parent.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(['msgfmt', '--check', '--check-format', '--statistics',
                             '-o', str(MO), str(PO)])
    if result.returncode == 0:
        with MO.open('rb') as stream:
            runtime = gettext.GNUTranslations(stream)
        for e in active:
            if not e.translated():
                continue
            if e.msgid_plural:
                for n in (0, 1, 2, 5, 21, 100):
                    actual = runtime.npgettext(e.msgctxt or '', e.msgid, e.msgid_plural, n) if e.msgctxt else runtime.ngettext(e.msgid, e.msgid_plural, n)
                    if actual != e.msgstr_plural[int(n != 1)]:
                        raise SystemExit(f'Compiled plural round-trip failed: {e.msgid}')
            else:
                actual = runtime.pgettext(e.msgctxt, e.msgid) if e.msgctxt else runtime.gettext(e.msgid)
                if actual != e.msgstr:
                    raise SystemExit(f'Compiled translation round-trip failed: {e.msgid}')
    return bool(errors or missing or result.returncode or (args.complete and (untranslated or fuzzy or source_missing)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('init')
    sub.add_parser('source-batch')
    b = sub.add_parser('batch')
    b.add_argument('start', type=int)
    b.add_argument('end', type=int)
    b.add_argument('--references', action='store_true')
    b.add_argument('--untranslated', action='store_true')
    a = sub.add_parser('apply')
    a.add_argument('file')
    a.add_argument('--replace', action='store_true')
    a.add_argument('--reviewer', default='English/context/Swedish/glossary')
    a.add_argument('--add-source', action='store_true', help='Allow exact current-source IDs absent from the PO')
    v = sub.add_parser('validate')
    v.add_argument('--complete', action='store_true')
    args = parser.parse_args()
    if args.command == 'init':
        init()
    elif args.command == 'source-batch':
        pkeys = {key(e) for e in read(PO)}
        swedish = {key(e): e for e in read(SV)}
        print(json.dumps([dict(id=entry_id(e), english=e.msgid, plural=e.msgid_plural,
                              context=e.msgctxt, references=e.occurrences, comments=e.comment,
                              swedish=forms(swedish[key(e)]) if key(e) in swedish else [])
                          for k, e in references().items() if k not in pkeys], ensure_ascii=False, indent=2))
    elif args.command == 'batch':
        batch(args)
    elif args.command == 'apply':
        apply(args)
    else:
        return validate(args)
    return 0


if __name__ == '__main__':
    sys.exit(main())
