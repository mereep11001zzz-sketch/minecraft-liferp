"""Set the three landing pages. The ice and landing comparisons use the same page layout."""
import argparse
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIGURES = [
    ("return-route.jpg", "水面から、低い岸へ戻る", "視点移動の順に、①出口を探す、②高い岩を回る、③浅底に着く、④低い岸に上がる。次の2頁は②の立点に固定。"),
    ("foot-targets.jpg", "同じ水面目線で、浅底と岸を指す", "左上の無印でまず出口を選ぶ。青丸は水中の砂底、黄丸は草越しに投影した岸の足場。"),
    ("steps.jpg", "浅底から岸へ、どちらの足が先に着くか", "同じ立点・水位・地形。浅底から砂縁までの8接地点に靴を置いた設計図。①、⑦、⑧を同じ倍率で見比べる。"),
]

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    spec=importlib.util.spec_from_file_location("inlet_layout",HERE.parent/"d02-ice"/"pages.py")
    layout=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(layout)
    layout.build(args.output, HERE, FIGURES, 95, "入り江の帰路　水位 Y = 0 m　足元の支持と水深", "landing-steps")
