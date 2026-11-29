from __future__ import annotations
import argparse, json
from .core import compare_manifests, inspect_archive

def main() -> None:
    parser=argparse.ArgumentParser(prog="apk-guard",description="Defensive APK archive and manifest inspection")
    sub=parser.add_subparsers(dest="command",required=True)
    p=sub.add_parser("inspect",help="Inspect APK ZIP structure and SHA-256");p.add_argument("apk")
    p=sub.add_parser("compare",help="Compare APKTool-decoded manifest XML files");p.add_argument("original");p.add_argument("modified")
    args=parser.parse_args(); result=inspect_archive(args.apk) if args.command=="inspect" else compare_manifests(args.original,args.modified)
    print(json.dumps(result,indent=2))
if __name__=="__main__":main()
