#!/usr/bin/env python3
"""Offline structural sanity checks for HeliBoard signed-ARGB theme files."""
import json
from pathlib import Path
folder=Path(__file__).resolve().parent.parent/'themes'
files=sorted(folder.glob('*.json'))
assert files, 'No themes found'
reference=None
for path in files:
    data=json.loads(path.read_text(encoding='utf-8'))
    assert isinstance(data,dict),path
    assert data['MAIN_BACKGROUND']==-16777216,path
    assert data['NAVIGATION_BAR']==-16777216,path
    assert data['STRIP_BACKGROUND']==-16777216,path
    assert len(data)==41,(path,len(data))
    assert all(isinstance(v,int) and not isinstance(v,bool) and -2147483648 <= v <= 2147483647 for v in data.values()),path
    if reference is None:reference=set(data)
    assert set(data)==reference,path
print(f'PASS: {len(files)} JSON themes, 41 integer colors each, pure-black backgrounds')
print('NOTE: structural validation is not an on-device HeliBoard import test.')
