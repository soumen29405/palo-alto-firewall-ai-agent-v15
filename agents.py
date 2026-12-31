"""Offline collaboration simulation; not an A2A implementation."""
import json
ALLOWED={"inventory","policy","review"}
def dispatch(sender,recipient,task,payload):
    if sender not in ALLOWED or recipient not in ALLOWED: raise ValueError("unknown role")
    if (sender,recipient,task)!=("inventory","policy","assess"): raise ValueError("route denied")
    if not isinstance(payload,list) or len(payload)>100: raise ValueError("invalid payload")
    if any(not isinstance(x,dict) or x.get("action") not in ("allow","deny") or x.get("source") not in ("any","internal") for x in payload): raise ValueError("invalid record")
    return {"task":task,"findings":[{"index":i,"type":"broad_source_candidate"} for i,x in enumerate(payload) if x["action"]=="allow" and x["source"]=="any"]}
def review(records):
    result=dispatch("inventory","policy","assess",records)
    return {"policy_agent":result,"review_agent":{"status":"pending_human_review","count":len(result["findings"])}}
if __name__=="__main__":
    print(json.dumps(review([{"action":"allow","source":"any"}]),indent=2))
