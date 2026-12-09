"""Verify captured input/output hashes and register all flora media."""
import hashlib
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
DESIGN=HERE.parents[3]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    images={}
    for filename in ("plate-provenance.json","J-contact-provenance.json"):
        provenance=json.loads((HERE/filename).read_text())
        for path,expected in provenance["inputs"].items():
            assert digest(DESIGN/path)==expected, path
        for path,expected in provenance["outputs"].items():
            assert digest(HERE/path)==expected, path
            images[path]={"sha256":expected,"capture_record":filename,
                          "inputs_match_current_files":True,"adoption":"pending"}
    plants=json.loads((HERE/"C-contact-verification.json").read_text())
    assert digest(HERE/"C-samples.npz")==plants["samples_sha256"]
    for path,expected in plants["ground_inputs"].items():
        assert digest(HERE.parent/"terrain"/path)==expected,path
    for path,expected in plants["image_sha256"].items():
        assert digest(HERE/path)==expected,path
        images[path]={"sha256":expected,"capture_record":"C-contact-verification.json",
                      "inputs_match_current_files":True,"adoption":"retained C, current combination pending"}
    models=json.loads((HERE/"verification.json").read_text())
    for name,record in models.items():
        assert digest(HERE/(name+".bbmodel"))==record["bbmodel_sha256"],name
    result={"base_commit":"a3666fbce4d9f1d0612d43ef12b9989d7c8271ca",
            "models":{name:record["bbmodel_sha256"] for name,record in models.items()},
            "images":images,"image_count":len(images),"model_count":len(models),
            "runtime_verified":False}
    (HERE/"media-manifest.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"model_count":len(models),"image_count":len(images),"all_input_output_hashes_match":True}))


if __name__=="__main__":
    main()
