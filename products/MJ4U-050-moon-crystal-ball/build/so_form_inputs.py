#!/usr/bin/env python3
"""Build the two inputs so_form.py / soat_thumb.py need, before Shopify publish.

Why: so_form.py reads BuildYou or Teeinblue configs; the reference uses Customall.
And our storefront JSON (api.teeinblue.com/api/merchant/campaigns/<shopify id>.json)
only exists after publish (404 for campaign 1127363 on 2026-12-01).

  00_cong0/so_form/mau_form.json  reference form, converted from cau_hinh_mau.json (Customall)
                                  into BuildYou shape (data.customizationForm.elements)
  00_cong0/so_form/minh.json      OUR form, built from artwork 1487523 version 3533011 and
                                  clipart category 2880813, in storefront-JSON shape.
                                  PRE-LAUNCH STAND-IN: replace with the real storefront JSON
                                  after the draft launch + sync, then re-run so_form/soat_thumb.
Quote option names on the reference come from its live form (00_phan-tich-mau.md); the
blank option's buyer-facing name is not in the config.
"""
import json, os

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RA = os.path.join(GOC, '00_cong0', 'so_form')
os.makedirs(RA, exist_ok=True)

# ---------- reference (Customall -> BuildYou shape) ----------
d = json.load(open(os.path.join(GOC, '00_cong0', 'cau_hinh_mau.json')))
aw = d['artworks'][0]
lay = {l['id']: l for l in aw['templates'][0]['layers']}
thu_tu = d['settings']['ordering'][aw['id']][0]
QUOTES = ['The beginning of our forever', 'The night we got married', 'The night you & I became us',
          'The night you became my mom', '(blank = custom quote)']
els = []
for i in thu_tu:
    l = lay[i]; p = l.get('personalized') or {}
    if not p.get('enable') or p.get('type') == 'dateAutoFill':
        continue
    if p.get('type') == 'clipartCategory':
        els.append(dict(type='dropdown', label=p['label'], helpText=p.get('help'),
                        typeConfig={'config': {'placeholder': p.get('placeholder'), 'defaultValue': 'The night you & I became us'}},
                        validationRules={'isRequired': True}, values=[{'value': q} for q in QUOTES]))
    elif l['type'] == 'MoonPhase':
        els.append(dict(type='date_picker', label=p['label'], helpText=p.get('help'),
                        typeConfig={'config': {'placeholder': p.get('placeholder')}},
                        validationRules={'isRequired': bool(p.get('required'))}, values=[]))
    else:  # text; the live page shows the name fields EMPTY (0/12), the text is a preview default only
        els.append(dict(type='text_input', label=p['label'], helpText=p.get('help'),
                        typeConfig={'config': {'placeholder': p.get('placeholder')}},
                        validationRules={'isRequired': bool(p.get('required')), 'maxLength': int(p['max']) if p.get('max') else None},
                        values=[]))
json.dump({'data': {'customizationForm': {'elements': els}}}, open(os.path.join(RA, 'mau_form.json'), 'w'), indent=1)

# ---------- ours (artwork 1487523 v3533011, template MM.DD.YYYY) ----------
HINT = "Please use standard English only and exclude emojis. If you don't want to include text, please hit a space bar."
U = 'users/47729/cliparts/2880813/261129_%s'
layers = [
    dict(id='layer-282499', type='clipart-category', name='Choose The Quote', form_label='Choose The Quote', required=True,
         clipart=2880813, default_value=U % 'KNSOg9sDsVzr6Edb_large.webp', customization_type='normal'),
    dict(id='layer-956244', type='paragraph', name='Enter Your Custom Quote', required=True, max_length=35,
         input_hint='Please INPUT BLANK SPACES between the texts to ensure the best look.', form_placeholder='Type here',
         customization_type='normal'),
    dict(id='layer-818141', type='moon-phase', name='Choose Your Special Date (Year > Month > Day)', required=True,
         input_hint='Select the date to display the moon phase', customization_type='normal'),
    dict(id='layer-879170', type='text', name='Date', customization_type='no_customization'),
    dict(id='layer-666991', type='text', name="Person's Name #1", form_label="Person's Name #1", required=True, max_length=12,
         input_hint=HINT, form_placeholder='Type here', customization_type='normal'),
    dict(id='layer-994603', type='text', name="Person's Name #2", form_label="Person's Name #2", required=True, max_length=12,
         input_hint=HINT, form_placeholder='Type here', customization_type='normal'),
    dict(id='layer-157179', type='text', name='Add a Family Line (optional)', form_label='Add a Family Line (optional)',
         required=False, max_length=34, form_placeholder='With love, Anna, Ben & Cara', customization_type='normal'),
]
opts = [('The Beginning of Our Forever', 'bC85enTUOGBHVDDV'), ('The Night We Got Married', 'qiBZZvxBJWVk2UDH'),
        ('The Night You & I Became Us', 'KNSOg9sDsVzr6Edb'), ('The Night You Became My Mom', 'AGiHuuKjG2ZQoU63'),
        ('Your Custom Quote', '6j6u7NF45JhHVenM')]
cat = dict(id=2880813, name='MJ4U-050 Quote', display_type='text', placeholder='Please select an option',
           show_clipart_name=True,
           options=[dict(name=n, url=U % (k + '_large.webp'), thumbnail=U % (k + '_thumbnail.webp')) for n, k in opts])
minh = dict(_note='PRE-LAUNCH stand-in built by build/so_form_inputs.py; replace with storefront JSON after draft launch',
            artworks=[dict(id=1487523, data=[dict(id='template-511204', layers=layers, positions=[l['id'] for l in layers])])],
            clipart_categories=[cat])
json.dump(minh, open(os.path.join(RA, 'minh.json'), 'w'), indent=1)
print('wrote', RA)
