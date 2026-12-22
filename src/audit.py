"""GEO audit scorer: 12 checks, weighted, honest verdict. By Camillo Dantas / Success Makers."""
CHECKS={"llms_txt":10,"robots_ai_bots":10,"schema_person_org":10,"about_page":8,"faq_schema":8,"sitemap":8,"https":6,"meta_description":6,"og_tags":6,"author_bio":8,"same_as":10,"fresh_content":10}
def score(results):
    total=sum(CHECKS.values()); got=sum(v for k,v in CHECKS.items() if results.get(k))
    pct=round(100*got/total,1)
    missing=[k for k in CHECKS if not results.get(k)]
    verdict="strong" if pct>=80 else "visible gaps" if pct>=50 else "largely invisible to AI"
    return {"score":pct,"verdict":verdict,"missing":missing}
if __name__=="__main__":
    import json,sys; print(json.dumps(score(json.loads(sys.argv[1]) if len(sys.argv)>1 else {}),indent=2))
