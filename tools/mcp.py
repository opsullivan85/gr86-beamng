import sys, json, urllib.request
def call(method, params=None, id=1):
    body = json.dumps({"jsonrpc":"2.0","id":id,"method":method,"params":params or {}}).encode()
    req = urllib.request.Request("http://127.0.0.1:29292/mcp", data=body, headers={"Content-Type":"application/json","Accept":"application/json, text/event-stream"})
    return json.loads(urllib.request.urlopen(req, timeout=120).read())
if __name__ == "__main__":
    if sys.argv[1] == "list":
        r = call("tools/list")
        for t in r["result"]["tools"]:
            print("==", t["name"], ":", t.get("description",""))
            print("   ", json.dumps(t.get("inputSchema",{}).get("properties",{})))
    else:
        name = sys.argv[1]; a = sys.argv[2] if len(sys.argv)>2 else "{}"
        if a.startswith("@"): args = json.load(open(a[1:]))
        elif a.startswith("lua:"): args = {"code": open(a[4:]).read()}
        else: args = json.loads(a)
        r = call("tools/call", {"name":name,"arguments":args})
        if "result" in r:
            for c in r["result"].get("content",[]):
                print(c.get("text", c))
            if r["result"].get("isError"): print("[isError]")
        else: print(json.dumps(r))
