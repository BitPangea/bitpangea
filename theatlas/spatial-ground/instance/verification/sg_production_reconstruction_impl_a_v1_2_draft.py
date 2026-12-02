# Frozen-instance candidate 1.2; trusted, quiescent local directory only.
import os, stat, json, hashlib, sys
from pathlib import Path
from fractions import Fraction
PINS = [["SG_World_Space_Instance_0001_Adoption_Manifest.json",1385,"590fc537a32b7d336e7ad59b7257815e6e42acfa"],["SG_World_Production_SCPE_01.fsf-cjson.json",10011,"262e1741a3b9190a7e6424cc3c97e6d963da6ad1"],["SG_World_Ground_Definition_01.sg-cjson.json",276,"e772c65a648a765178617d77e4fdfadb7ae02bfa"],["FSF_World_SCPE_Production_Reference_0001.json",583,"0603abfda3413f4302441712bfd14ba40ea96782"],["SG_World_Production_Conformance_Reconstruction_Proof_01.json",1432,"c057dc98d5e3a7bbee13516424e96087d8125e81"],["SG_World_Production_SCPE_01.integrity.json",422,"757be16b58704813e554662a9cf403e5e433068b"]]
class VerificationError(Exception): pass
def require(ok, message):
    if not ok: raise VerificationError(message)
def no_dupes(pairs):
    d={}
    for k,v in pairs:
        require(k not in d,"duplicate key")
        d[k]=v
    return d
def load(base):
    require(not base.is_symlink() and base.resolve()==base.absolute(),"directory alias")
    raw={}
    for name,size,pin in PINS:
        p=base/name
        require(not p.is_symlink(),"symlink")
        with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),"rb") as f:
            require(stat.S_ISREG(os.fstat(f.fileno()).st_mode),"not regular")
            data=f.read(size+1)
        require(len(data)==size,"stored length")
        require(hashlib.sha1(b"blob "+str(size).encode()+b"\0"+data).hexdigest()==pin,"blob mismatch")
        raw[name]=data
    require(hashlib.sha256(raw[PINS[0][0]]).hexdigest()=="2fbdaf154e2bda53ade37cc8fafff06062801c11108c05f0e47c0b076b3326bb","manifest SHA256 mismatch")
    parsed=[json.loads(raw[n].decode("utf-8"),object_pairs_hook=no_dupes) for n,_,_ in PINS]
    m,fsf,sg,ref,proof,integrity=parsed
    digests={}
    for i,expected in [(1,m["fsf_geometry_reference"]["geometry_sha256"]),(2,m["ground_definition"]["sha256"]),(3,m["fsf_geometry_reference"]["reference_record_sha256"]),(4,m["conformance_reconstruction_proof"]["sha256"])]:
        n=PINS[i][0]; data=raw[n]
        if i in (1,2):
            require(data.endswith(b"}\n"),"payload envelope")
            payload=data[:-1]
        else: payload=data
        h=hashlib.sha256(payload).hexdigest()
        require(h==expected,"SHA256 mismatch")
        digests[n]={"raw":hashlib.sha256(data).hexdigest(),"verified":h,"basis":"canonical_payload" if i in (1,2) else "raw_file"}
    require(integrity["target"]==PINS[1][0] and integrity["canonical_byte_length"]==10010 and integrity["algorithm"]=="SHA-256" and integrity["digest_hex"]==ref["integrity"]["digest_hex"]==digests[PINS[1][0]]["verified"],"integrity linkage")
    require(ref["record"]=="FSF-WORLD-SCPE-0001" and ref["artifact"]==PINS[1][0] and ref["governing_specification"]=="FSF-SPEC-1.0" and proof["result"]=="PASS" and proof["fsf_geometry"]==PINS[1][0] and proof["ground_definition"]==PINS[2][0] and proof["production_reference"]==PINS[3][0],"record linkage")
    return fsf,sg,ref,digests
def main():
    fsf,sg,ref,digests=load(Path(sys.argv[1]))
    require(fsf["type"]=="fsf.scpe","reconstruction check")
    require(len(fsf["vertices"])==128,"reconstruction check")
    require(sg["type"]=="bitpangea.spatial-ground.definition","reconstruction check")
    require(sg["format"]=="SG-CJSON-1.0","reconstruction check")
    require(sg["model"]=="CMPM-1.0","reconstruction check")
    require(sg["specification"]=="SG-SPEC-1.0","reconstruction check")
    require(sg["fsf"]=={"lineage":"FSF-SPEC","specification":"FSF-SPEC-1.0"} or sg["fsf"]=={"specification":"FSF-SPEC-1.0","lineage":"FSF-SPEC"},"reconstruction check")
    require(sg["limit_convention"]=="closed-world-space","reconstruction check")
    require(sg["expression"]["op"]=="fsf","reconstruction check")
    require(sg["expression"]["value"]==ref["record"],"reconstruction check")
    
    actual=digests[PINS[1][0]]["verified"]
    require(actual==ref["integrity"]["digest_hex"],"reconstruction check")
    
    def crpc(o):
        n=int(o["n"]); d=int(o["d"])
        if d<=0: raise ValueError("bad denominator")
        f=Fraction(n,d)
        if str(f.numerator)!=o["n"] or str(f.denominator)!=o["d"]:
            raise ValueError("noncanonical CRPC")
        return f
    
    pts=[(crpc(v["x"]),crpc(v["y"])) for v in fsf["vertices"]]
    D=Fraction(1000000)
    
    def orient(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    
    def onseg(a,b,p):
        return orient(a,b,p)==0 and min(a[0],b[0])<=p[0]<=max(a[0],b[0]) and min(a[1],b[1])<=p[1]<=max(a[1],b[1])
    
    def classify(p):
        x,y=p
        if not (-D<=x<=D and -D<=y<=D):
            return "INVALID_INPUT"
        n=len(pts)
        for i in range(n):
            if onseg(pts[i],pts[(i+1)%n],p):
                return "WORLD"
        inside=False
        for i in range(n):
            a=pts[i]; b=pts[(i+1)%n]
            # exact half-open ray crossing to +x
            if (a[1] > y) != (b[1] > y):
                xint = a[0] + (y-a[1])*(b[0]-a[0])/(b[1]-a[1])
                if xint > x:
                    inside=not inside
        return "WORLD" if inside else "NON_WORLD"
    
    tests={
        "origin": (Fraction(0),Fraction(0)),
        "canonical_start_vertex": pts[0],
        "first_edge_midpoint": ((pts[0][0]+pts[1][0])/2,(pts[0][1]+pts[1][1])/2),
        "east_valid_nonworld": (Fraction(490000),Fraction(0)),
        "north_valid_nonworld": (Fraction(0),Fraction(490000)),
        "valid_survey_outer_nonworld": (Fraction(750000),Fraction(0)),
        "invalid_survey": (Fraction(1000001),Fraction(0)),
    }
    results={k:classify(v) for k,v in tests.items()}
    expected={
        "origin":"WORLD",
        "canonical_start_vertex":"WORLD",
        "first_edge_midpoint":"WORLD",
        "east_valid_nonworld":"NON_WORLD",
        "north_valid_nonworld":"NON_WORLD",
        "valid_survey_outer_nonworld":"NON_WORLD",
        "invalid_survey":"INVALID_INPUT",
    }
    require(results==expected,"reconstruction check")
    
    # geometry checks
    area2=sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(pts,pts[1:]+pts[:1]))
    require(area2>0,"reconstruction check")
    require(len(set(pts))==128,"reconstruction check")
    require(all(-D<=x<=D and -D<=y<=D for x,y in pts),"reconstruction check")
    
    out={"implementation":"SG-PROD-RECON-PY-1.2-DRAFT","result":"PASS","tests":results,"vertex_count":128,
         "fsf_sha256":actual,"sg_sha256":digests[PINS[2][0]]["verified"]}
    out["integrity"]=digests
    print(json.dumps(out,sort_keys=True,separators=(",",":")))

if __name__=="__main__":
    try:
        main()
    except VerificationError as e:
        print(json.dumps({"result":"FAIL","category":"VERIFICATION_REJECTED","detail":str(e)}),file=sys.stderr)
        sys.exit(2)
    except (ValueError, KeyError, TypeError) as e:
        print(json.dumps({"result":"FAIL","category":"INVALID_ARTIFACT"}),file=sys.stderr)
        sys.exit(3)
    except Exception:
        print(json.dumps({"result":"FAIL","category":"OPERATIONAL_FAILURE"}),file=sys.stderr)
        sys.exit(4)
