#!/usr/bin/env python3
"""Offline frozen-instance 1.4 qualification; never mutate the source corpus."""
import argparse, hashlib, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

NAMES = [
    'SG_World_Space_Instance_0001_Adoption_Manifest.json',
    'SG_World_Production_SCPE_01.fsf-cjson.json',
    'SG_World_Ground_Definition_01.sg-cjson.json',
    'FSF_World_SCPE_Production_Reference_0001.json',
    'SG_World_Production_Conformance_Reconstruction_Proof_01.json',
    'SG_World_Production_SCPE_01.integrity.json',
]
PINS = ['590fc537a32b7d336e7ad59b7257815e6e42acfa','262e1741a3b9190a7e6424cc3c97e6d963da6ad1','e772c65a648a765178617d77e4fdfadb7ae02bfa','0603abfda3413f4302441712bfd14ba40ea96782','c057dc98d5e3a7bbee13516424e96087d8125e81','757be16b58704813e554662a9cf403e5e433068b']
SOURCE = ['sg_production_reconstruction_impl_a_v1_4_draft.py','sg_production_reconstruction_impl_b_v1_4_draft.mjs']
SOURCE_PINS = ['53a12624a8caa529af4e638ca85e8d43b79940da','8fa469ce3cc864bcf47abb93a0d429dd21921d38']
EXPECTED = {'origin':'WORLD','canonical_start_vertex':'WORLD','first_edge_midpoint':'WORLD','east_valid_nonworld':'NON_WORLD','north_valid_nonworld':'NON_WORLD','valid_survey_outer_nonworld':'NON_WORLD','invalid_survey':'INVALID_INPUT'}
CAT = {2:'VERIFICATION_REJECTED',3:'INVALID_ARTIFACT',4:'OPERATIONAL_FAILURE'}

def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def sha(b): return hashlib.sha256(b).hexdigest()
def run(cmd, stdin=None):
    p = subprocess.run(cmd, input=stdin, capture_output=True, timeout=10)
    return {'exit':p.returncode,'stdout':p.stdout.decode('utf-8',errors='backslashreplace'),'stderr':p.stderr.decode('utf-8',errors='backslashreplace')}
def result(r):
    try: return json.loads(r['stdout'] if r['exit']==0 else r['stderr'])
    except (ValueError,TypeError): return None
def failure(r):
    v=result(r)
    return bool(r['exit'] in CAT and not r['stdout'] and v=={'result':'FAIL','category':CAT[r['exit']]})
def write_json(p,obj): p.write_bytes((json.dumps(obj,indent=2)+'\n').encode())

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('source',type=Path); ap.add_argument('production',type=Path); ap.add_argument('output',type=Path); a=ap.parse_args()
    src=a.source.resolve(strict=True); prod=a.production.resolve(strict=True)
    paths=[src/n for n in SOURCE]+[prod/n for n in NAMES]
    before={p.name:{'bytes':len(b:=p.read_bytes()),'git_blob':blob(b),'sha256':sha(b)} for p in paths}
    if [before[p.name]['git_blob'] for p in paths]!=SOURCE_PINS+PINS: raise SystemExit('source or artifact pin mismatch')
    py=[sys.executable,str(paths[0])]; js=['node',str(paths[1])]; commands=[py,js]
    syntax=[run([sys.executable,'-m','py_compile',str(paths[0])]),run(['node','--check',str(paths[1])])]
    baseline=[run(c+[str(prod)]) for c in commands]; opt=run([sys.executable,'-O',str(paths[0]),str(prod)])
    records=[]
    def record(name, runs, expect):
        records.append({'id':name,'expected_exit':expect,'runs':runs,'fail_closed':all(failure(r) for r in runs),'category_parity':len({r['exit'] for r in runs})==1,'expected_category':all(r['exit']==expect and failure(r) for r in runs)})
    with tempfile.TemporaryDirectory(prefix='sg-r14-') as td:
        root=Path(td).resolve(); original={n:(prod/n).read_bytes() for n in NAMES}
        def mutate(name, changes):
            d=root/name; shutil.copytree(prod,d)
            for i, transform in changes.items():
                p=d/NAMES[i]; p.write_bytes(transform(p.read_bytes()))
            record(name,[run(c+[str(d)]) for c in commands],2)
        mutate('coordinate_same_length',{1:lambda b:b.replace(b'-450000',b'-450001',1)})
        mutate('ground_leaf_same_length',{2:lambda b:b.replace(b'0001',b'0002',1)})
        for i in (1,2):
            for name,fn in [('missing_lf',lambda b:b[:-1]),('extra_lf',lambda b:b+b'\n'),('crlf',lambda b:b[:-1]+b'\r\n'),('bom',lambda b:b'\xef\xbb\xbf'+b),('extra_whitespace',lambda b:b' '+b)]: mutate(f'{name}_{i}',{i:fn})
        mutate('duplicate_key',{1:lambda b:b.replace(b'{"type":',b'{"type":"fsf.scpe","type":',1)})
        mutate('reordered_keys',{2:lambda b:(json.dumps(dict(reversed(list(json.loads(b).items()))),separators=(',',':'))+'\n').encode()})
        for i in (0,3,4,5): mutate(f'alter_record_{i}',{i:lambda b:b.replace(b'"record"',b'"Record"',1)})
        mutate('invalid_utf8',{1:lambda b:b'\xff'+b[1:]})
        mutate('malformed_json',{1:lambda b:b[:-2]+b']\n'})
        mutate('oversized',{1:lambda b:b+b'X'*1048576})
        for i in range(6):
            d=root/f'missing_{i}';shutil.copytree(prod,d);(d/NAMES[i]).unlink();record(d.name,[run(c+[str(d)]) for c in commands],2)
        d=root/'symlink_file';shutil.copytree(prod,d);(d/NAMES[1]).unlink();(d/NAMES[1]).symlink_to(prod/NAMES[1]);record(d.name,[run(c+[str(d)]) for c in commands],2)
        d=root/'dangling_symlink';shutil.copytree(prod,d);(d/NAMES[1]).unlink();(d/NAMES[1]).symlink_to(root/'absent');record(d.name,[run(c+[str(d)]) for c in commands],2)
        d=root/'directory_file';shutil.copytree(prod,d);(d/NAMES[1]).unlink();(d/NAMES[1]).mkdir();record(d.name,[run(c+[str(d)]) for c in commands],2)
        d=root/'fifo_file';shutil.copytree(prod,d);(d/NAMES[1]).unlink();os.mkfifo(d/NAMES[1]);record(d.name,[run(c+[str(d)]) for c in commands],2)
        d=root/'symlink_base';d.symlink_to(prod,target_is_directory=True);record(d.name,[run(c+[str(d)]) for c in commands],2)
        for name,arg in [('missing_base',str(root/'absent')),('relative_base','production'),('dotdot_base',str(root)+'/../'+root.name),('trailing_slash',str(prod)+'/')]:record(name,[run(c+[arg]) for c in commands],2)
        record('no_argument',[run(c) for c in commands],4)
        record('extra_argument',[run(c+[str(prod),'extra']) for c in commands],4)
        # Internally consistent replacement of geometry plus reference, integrity, manifest hashes.
        d=root/'coordinated_substitution';shutil.copytree(prod,d)
        g=(d/NAMES[1]);g.write_bytes(g.read_bytes().replace(b'-450000',b'-450001',1));new=sha(g.read_bytes()[:-1]);ref=json.loads(original[NAMES[3]]);ref['integrity']['digest_hex']=new;write_json(d/NAMES[3],ref)
        integ=json.loads(original[NAMES[5]]);integ['digest_hex']=new;write_json(d/NAMES[5],integ)
        m=json.loads(original[NAMES[0]]);m['fsf_geometry_reference']['geometry_sha256']=new;m['fsf_geometry_reference']['reference_record_sha256']=sha((d/NAMES[3]).read_bytes());write_json(d/NAMES[0],m)
        record(d.name,[run(c+[str(d)]) for c in commands],2)
        optimized_negative=run([sys.executable,'-O',str(paths[0]),str(root/'coordinate_same_length')])
    # Parser units bypass pins explicitly, not an alternative accepted verifier input route.
    cases=[('valid_object',b'{"a":1,"b":[true,null,"x"]}',True),('valid_whitespace',b' \n{"a":1}\t',True),('valid_distinct_nested_keys',b'{"a":1,"b":{"a":2}}',True),('valid_utf8','{"é":"😀"}'.encode(),True),('duplicate',b'{"a":1,"a":2}',False),('escaped_duplicate',b'{"a":1,"\\u0061":2}',False),('nested_duplicate',b'{"x":[{"a":1,"a":2}]}',False),('unicode_duplicate','{"😀":1,"\\ud83d\\ude00":2}'.encode(),False),('bom',b'\xef\xbb\xbf{}',False),('invalid_utf8',b'{"x":"\xff"}',False),('nan',b'{"x":NaN}',False),('infinity',b'{"x":Infinity}',False),('negative_infinity',b'{"x":-Infinity}',False),('trailing_comma',b'{"x":1,}',False),('leading_zero',b'{"x":01}',False),('trailing_junk',b'{}x',False),('bad_escape',b'{"x":"\\q"}',False),('unescaped_control',b'{"x":"\x01"}',False),('empty',b'',False),('depth_129',b'['*129+b'0'+b']'*129,False),('exponent_overflow',b'1e400',False),('unpaired_surrogate',b'"\\ud800"',False),('depth_128',b'['*128+b'0'+b']'*128,True),('empty_depth_129',b'['*129+b']'*129,False),('empty_depth_128',b'['*128+b']'*128,True),('surrogate_key',b'{"\\ud800":1}',False),('surrogate_low',b'"\\udc00"',False),('surrogate_pair',b'"\\ud83d\\ude00"',True),('finite_exponent',b'1e308',True),('negative_overflow',b'-1e400',False),('brackets_in_string',b'"[[[[[["',True)]
    feed=json.dumps([b.hex() for _,b,_ in cases]).encode()
    pcode='import importlib.util,json,sys; s=importlib.util.spec_from_file_location("candidate",sys.argv[1]); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)\nfor x in json.load(sys.stdin):\n try: m.strict_json(bytes.fromhex(x)); print("ACCEPT")\n except Exception as e: print(type(e).__name__)'
    jcode='import {strictJson} from '+json.dumps(paths[1].as_uri())+';import fs from "node:fs";for(const x of JSON.parse(fs.readFileSync(0,"utf8"))){try{strictJson(Buffer.from(x,"hex"));console.log("ACCEPT")}catch(e){console.log(e.constructor.name)}}'
    pr=[run([sys.executable,'-c',pcode,str(paths[0])],feed),run(['node','--input-type=module','-e',jcode],feed)]
    if any(r['exit'] or r['stderr'] or len(r['stdout'].splitlines())!=len(cases) for r in pr):raise SystemExit('parser harness failure')
    units=[{'id':name,'hex':b.hex(),'expected_accept':exp,'python':p,'node':j} for (name,b,exp),p,j in zip(cases,pr[0]['stdout'].splitlines(),pr[1]['stdout'].splitlines())]
    after={p.name:blob(p.read_bytes()) for p in paths}
    evidence={'parent_commit':'6787dd65576d4e31faf71cc24ab6233958baa0d9','environment':{'python':sys.version.split()[0],'node':run(['node','--version'])['stdout'].strip(),'platform':sys.platform,'kernel':os.uname().release},'identities':before,'syntax':syntax,'positive':baseline,'positive_optimized':opt,'negative_optimized':optimized_negative,'negative':records,'parser_units':units,'source_and_artifacts_unchanged':all(after[n]==v['git_blob'] for n,v in before.items())}
    write_json(a.output,evidence)
    v=[result(r) for r in baseline]; parity=all({k:x for k,x in w.items() if k!='implementation'}=={k:x for k,x in v[0].items() if k!='implementation'} for w in v)
    print(json.dumps({'syntax_exit':[x['exit'] for x in syntax],'positive_exit':[x['exit'] for x in baseline],'membership_expected':all(x['tests']==EXPECTED for x in v),'positive_full_parity':parity,'negative_cases':len(records),'negative_fail_closed':sum(x['fail_closed'] for x in records),'negative_expected_category':sum(x['expected_category'] for x in records),'negative_deviations':[{k:x[k] for k in ('id','expected_exit','runs')} for x in records if not x['expected_category']],'parser_expected':sum(x['expected_accept'] is not None for x in units),'parser_expected_pass':sum(x['expected_accept'] is not None and (x['python']=='ACCEPT')==x['expected_accept'] and (x['node']=='ACCEPT')==x['expected_accept'] for x in units),'parser_exploratory':[x for x in units if x['expected_accept'] is None],'optimized':[opt['exit'],optimized_negative['exit'],failure(optimized_negative)],'unchanged':evidence['source_and_artifacts_unchanged']},indent=2))
if __name__=='__main__':main()
