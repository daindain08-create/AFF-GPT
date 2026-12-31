#!/usr/bin/env python3
"""AFF_GPT R2 review candidate: read-only audit of the public derivative evidence.
This is an offline consistency check, not a test of live execution or authorization.
Python 3 standard library only. Run from any directory: python Offline_Audit.py
"""
import collections
import hashlib
import json
from pathlib import Path
import sys

def require(condition, message):
    if not condition:
        raise ValueError(message)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def audit(root):
    names = {'TASK.txt', 'TASK.ref.json', 'ANSWER.txt', 'UPDATED.txt', 'case_records.json'}
    manifest = {}
    for line in (root / 'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
        h, name = line.split('  ', 1)
        require(name in names and name not in manifest, 'Unexpected or duplicate manifest entry')
        require(len(h) == 64 and all(c in '0123456789abcdef' for c in h), 'Invalid digest')
        manifest[name] = h
    require(set(manifest) == names, 'Incomplete manifest')
    require({p.name for p in root.iterdir()} == names | {'SHA256SUMS.txt'}, 'Unexpected evidence-directory contents')
    files = {}
    for name, h in sorted(manifest.items()):
        p = root / name
        require(p.is_file() and not p.is_symlink(), f'{name}: missing or not a regular file')
        data = p.read_bytes()
        require(sha(data) == h, f'{name}: hash mismatch')
        files[name] = data
    print('PUBLIC_DATA_SHA256=5/5 PASS')
    ref = json.loads(files['TASK.ref.json'])
    task, answer = files['TASK.txt'], files['ANSWER.txt']
    require(all(b.isascii() and b'\r' not in b and b.endswith(b'\n') for b in (task, answer, files['UPDATED.txt'])), 'Encoding/line endings')
    require(ref['trial_id']=='T04-S' and ref['filename']=='TASK.txt' and ref['file_alias']=='input-01' and ref['revision_alias']=='input-rev-01', 'Reference aliases')
    require(ref['encoding']=='ASCII' and ref['line_endings']=='LF', 'Reference encoding')
    require(ref['bytes']==len(task) and ref['sha256']==sha(task), 'Task reference mismatch')
    lines = task.decode('ascii').splitlines()
    require(lines[:3]==['TRIAL=T04-S','SCHEMA=synthetic-id-count-v1','FIELDS=id,color'], 'Task header mismatch')
    rows = [line.split(',') for line in lines[3:]]
    require(all(len(row)==2 and all(row) for row in rows), 'Malformed data row')
    counts = collections.Counter(row[0] for row in rows)
    require(len(rows)==4 and counts=={'A01':2,'B02':1,'C03':1}, 'Unexpected synthetic task result')
    expected = '\n'.join(['TRIAL=T04-S','INPUT_FILE_ID='+ref['file_alias'],'INPUT_REVISION='+ref['revision_alias'],'INPUT_SHA256='+sha(task),f'DATA_ROWS={len(rows)}',f'DISTINCT_IDS={len(counts)}','ID,COUNT'] + [f'{key},{value}' for key,value in sorted(counts.items())])+'\n'
    require(expected.encode('ascii')==answer, 'Answer differs from deterministic expected bytes')
    print(f'TASK_REFERENCE_AND_EXPECTED_ANSWER=PASS ({len(answer)} public bytes)')
    print('ROWS=4 DISTINCT_IDS=3 COUNTS=A01:2,B02:1,C03:1')
    r=json.loads(files['case_records.json']); require(r['schema']=='aff-public-evidence-v1','Record schema')
    c,m,u,s=(r[k] for k in ('T03C','T04-M','T04-U','T04-S'))
    require(c['public_updated_bytes']==len(files['UPDATED.txt']) and c['public_updated_sha256']==sha(files['UPDATED.txt']), 'T03C updated data linkage')
    require(c['file_alias']==c['sender_file_alias']==c['receiver_file_alias'], 'T03C aliases')
    require(c['claim_ms']-c['arm_ms']==620883 and c['sender_closed_ms']-c['claim_ms']==3153, 'T03C time intervals')
    require(c['claim_ms']<c['reserve_ms']<c['mail_call_ms']<c['mail_return_ms'] and c['event_ms']<c['verified_ms'], 'T03C record ordering')
    require(c['gmail_time_resolution_ms']==1000,'Gmail timestamp granularity')
    print('T03C_RECORD_AND_PAYLOAD_LINKAGE=PASS (not delivery proof)')
    require(m['retrieved_body'].removesuffix('\r\n')!=m['expected_body'] and m['snippet_as_reported']==m['expected_body'] and '\r\n' in m['retrieved_body'], 'Mismatch example')
    require(m['body_state']=='MISMATCH' and u['body_state']=='UNAVAILABLE' and u['retrieved_body'] is None,'Failure distinction')
    require(all(x['decision']=='HOLD' and not x['input_read_reported'] and not x['answer_saved_reported'] for x in (m,u)), 'HOLD record consistency')
    require(u['deadline_to_pause_reflection_ms']==283785,'T04-U deadline offset')
    require(s['event_ms']==19129 and s['task_verified_ms']==69642 and s['pause_reflection_ms']<s['paused_readback_ms']<s['reference_verified_ms']<s['task_verified_ms'], 'T04-S event intervals')
    require(s['answer_created_ms']<s['answer_readback_ms'] and s['separate_approval_reported'] and s['answer_files_observed']==1, 'T04-S output record')
    require(s['deadline_to_paused_readback_ms']==958 and s['deadline_task_already_paused_reported'] and not s['deadline_task_extra_stop_reported'], 'T04-S terminal observation')
    print('FAILURE_RECORDS_AND_TIME_INTERVALS=PASS (normalized records only)')
    print('SCOPE=PUBLIC_DERIVATIVE_BYTES_AND_RECORD_CONSISTENCY_ONLY')
    return 0

if __name__=='__main__':
    try:
        sys.exit(audit(Path(__file__).resolve().parent / 'evidence'))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print('FAIL:',exc,file=sys.stderr)
        sys.exit(1)
