import argparse, ast, json, re
from pathlib import Path

def rescue(text):
    changes=[]; candidate=text.strip()
    fence=re.fullmatch(r"```(?:json)?\s*(.*?)\s*```",candidate,re.S|re.I)
    if fence: candidate=fence.group(1); changes.append("removed Markdown code fence")
    fixed=re.sub(r",\s*([}\]])",r"\1",candidate)
    if fixed!=candidate: changes.append("removed trailing comma"); candidate=fixed
    fixed=re.sub(r"([{,]\s*)([A-Za-z_][\w-]*)(\s*:)",r'\1"\2"\3',candidate)
    if fixed!=candidate: changes.append("quoted unquoted object key"); candidate=fixed
    try: value=json.loads(candidate)
    except json.JSONDecodeError:
        try: value=ast.literal_eval(candidate); candidate=json.dumps(value,ensure_ascii=False); changes.append("converted Python literals or quotes")
        except (ValueError,SyntaxError) as e: raise ValueError(f"Unable to repair JSON conservatively: {e}") from e
    return value,changes

def main(argv=None):
    p=argparse.ArgumentParser(description="Conservatively repair common malformed JSON"); p.add_argument("file"); p.add_argument("--output","-o"); p.add_argument("--audit")
    a=p.parse_args(argv); value,changes=rescue(Path(a.file).read_text()); output=json.dumps(value,ensure_ascii=False,indent=2)+"\n"
    if a.output: Path(a.output).write_text(output)
    else: print(output)
    audit="# JSON Rescue Audit\n\n"+("\n".join(f"- {x}" for x in changes) or "- Input was already valid JSON")+"\n"
    if a.audit: Path(a.audit).write_text(audit)

if __name__ == "__main__": main()
