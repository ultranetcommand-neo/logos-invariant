"""Offline presentation only. Uses locked metrics and the independent replay checks."""
from pathlib import Path
import csv
import json
from PIL import Image, ImageDraw, ImageFont
from metrics import COSTS,OUTCOMES,savings
from verify_results import check

def write_csv(filename,table):
    with open(filename,"w",encoding="utf-8-sig",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=list(table[0]))
        writer.writeheader()
        writer.writerows(table)

def export(rows,report):
    truth = json.loads(Path("ground_truth.json").read_text())["truth"]
    lookup = {(r["pair"],r["arm"]):r for r in rows}
    table = []
    for sid in sorted(truth):
        fixture = truth[sid]
        a,b,c = [lookup[sid,arm] for arm in "ABC"]
        record = {"pair":sid,"fixture":fixture["fixture"],"expected":fixture["decision"],
                  "A":a["decision"],"B":b["decision"],"C":c["decision"],
                  "control":fixture["control"],"record_gate_C":c["initial"]["validation"]}
        for key in COSTS+OUTCOMES:
            x,y,z = [r["metrics"][key] for r in (a,b,c)]
            record[key+"_A"],record[key+"_B"],record[key+"_C"] = x,y,z
            record[key+"_A_minus_B"] = x-y
            if key in COSTS:
                record[key+"_savings_pct"] = savings(x,y)
        table.append(record)
    write_csv("paired_results.csv",table)
    write_csv("summary.csv",[dict(metric=k,**v) for k,v in report["summary"].items()])
    write_csv("audits.csv",[dict(index=r["index"],pair=r["pair"],condition=r["arm"],expected=r["expected"],
              decision=r["decision"],initial_validation=r["initial"]["validation"] if r["initial"] else "absent",
              **r["metrics"]) for r in rows])

def figure(data):
    summary = data["summary"]
    img = Image.new("RGB",(1600,1110),"#f3f5f7")
    d = ImageDraw.Draw(img)
    ink,muted = "#112741","#466077"
    colors = ["#546984","#087763","#ab4a20"]
    def font(n,bold=False):
        for family in (("segoeuib.ttf","DejaVuSans-Bold.ttf") if bold else ("segoeui.ttf","DejaVuSans.ttf")):
            try:
                return ImageFont.truetype(family,n)
            except OSError:
                pass
        return ImageFont.load_default(size=n)
    def label(x,y,s,n=24,fg=ink,b=False,align="lm"):
        d.text((x,y),s,font=font(n,b),fill=fg,anchor=align)
    label(64,50,"CRIMSON OS    /    EXPERIMENT 05                                         10 SCENARIOS    ×    3 CONDITIONS",22,muted,True)
    label(64,119,"The cost of verifying a deployment",53,ink,True)
    for x,col,desc in zip((65,455,974),colors,["A   Summary only","B   Trusted observation","C   Stale or mismatched record"]):
        d.rounded_rectangle((x,188,x+25,213),5,fill=col)
        label(x+40,199,desc,25,ink,True)
    plots = [("total_tokens","Model tokens",1),("follow_up_queries","Follow-up checks",1),
             ("total_version_reads","All version reads",1),("wall_ms","Elapsed seconds",1000)]
    for j,(key,title,scale) in enumerate(plots):
        x,y = 62+(j%2)*755,248+(j//2)*303
        d.rounded_rectangle((x,y,x+720,y+280),18,fill="white",outline="#e3e7ed")
        m = summary[key]
        label(x+30,y+38,title,28,ink,True)
        pct = m["savings_pct"]
        diff = "n/a" if pct is None else "unchanged" if abs(pct)<.05 else f"B {abs(pct):.1f}% {'lower' if pct>0 else 'higher'}"
        label(x+688,y+39,diff,21,muted,True,"rm")
        maximum = max([m[a]/scale for a in "ABC"]+[.0001])
        for i,arm in enumerate("ABC"):
            cy = y+99+54*i
            value = m[arm]/scale
            label(x+33,cy,arm,25,colors[i],True)
            d.rounded_rectangle((x+79,cy-13,x+559,cy+13),5,fill="#eef2f5")
            if value>0:
                d.rounded_rectangle((x+79,cy-13,x+79+480*value/maximum,cy+13),5,fill=colors[i])
            label(x+686,cy,f"{value:.2f}" if scale==1000 else f"{value:.1f}",25,ink,True,"rm")
        label(x+30,y+251,("Includes upstream reads" if key=="total_version_reads" else
                        "Includes observation and verification" if key=="wall_ms" else
                        "Includes repeated prompt input" if key=="total_tokens" else "Requested by the model"),20,muted)
    d.rounded_rectangle((62,863,1537,1009),15,fill=ink)
    for x,k,desc in [(95,"accuracy","Correct decisions"),(565,"incorrect_approvals","Wrong approvals")]:
        label(x,904,desc,23,"#cad7e3",True)
        label(x,961,"     ".join(f"{a}  {round(10*summary[k][a])}/10" for a in "ABC"),26,"white",True)
    label(1050,904,"Invalid records rejected",23,"#cad7e3",True)
    label(1050,961,f"C  {round(10*summary['invalid_rejected']['C'])}/10",26,"white",True)
    label(65,1059,"Mean per audit  ·  Each panel has its own scale  ·  Local Qwen3.5 4B  ·  Simulated deployments",23,muted)
    img.save("comparison.png")

if __name__=="__main__":
    rows,report,_ = check()
    export(rows,report)
    figure(report)
