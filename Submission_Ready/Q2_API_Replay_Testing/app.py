"""Single-process simulated ledger. Set FRUGAL_DEMO_KEY for a separate client."""
import hashlib
import hmac
import json
import os
import secrets
import time
from threading import Lock

from fastapi import FastAPI, Header, HTTPException, Request, Response

app = FastAPI()
KEY = os.environ.get("FRUGAL_DEMO_KEY", secrets.token_hex(32)).encode()
records = {}
creation_keys = set()
lock = Lock()


def mac(key, body, timestamp, txid, record):
    fields = [body] + [str(v).encode() for v in (timestamp, record["nonce"], record["issued"], record["salt"], txid)]
    message = b"".join(len(v).to_bytes(8, "big")+v for v in fields)
    return hmac.digest(key, message, "sha512").hex()


def event(previous, state, amount):
    data = json.dumps([previous,state,amount],separators=(",",":")).encode()
    return dict(previous=previous,state=state,amount=amount,digest=hashlib.sha256(data).hexdigest())


@app.get("/health")
def health():
    return {"status":"ok"}


@app.post("/transactions", status_code=201)
def create(response: Response, idempotency_key: str | None = Header(default=None, min_length=1, max_length=128)):
    txid = secrets.token_hex(16)
    record = dict(nonce=secrets.token_hex(24), salt=secrets.token_hex(16), issued=time.time_ns()//1000,
                  events=[event("0"*64,"pending",0)])
    with lock:
        if idempotency_key is not None:
            if idempotency_key in creation_keys:
                raise HTTPException(409, "Creation key already used")
            creation_keys.add(idempotency_key)
        records[txid] = record
    response.headers.update({"X-Transaction-Id":txid,"X-Server-Nonce":record["nonce"],
                             "X-Server-Timestamp":str(record["issued"]),"X-Salt":record["salt"]})
    return {"state":"pending", "transaction_id":txid, "issued_us":record["issued"]}


@app.put("/transactions/{txid}")
async def settle(txid: str, request: Request):
    raw = await request.body()
    timestamp = request.headers.get("x-client-timestamp","")
    with lock:
        record = records.get(txid)
        if record is None:
            raise HTTPException(404,"Unknown transaction")
        now = time.time_ns()//1000
        if not timestamp.isascii() or not timestamp.isdecimal() or len(timestamp)>18 or abs(now-int(timestamp))>5_000_000 or now-record["issued"]>30_000_000:
            raise HTTPException(401,"Expired challenge or timestamp")
        if not hmac.compare_digest(mac(KEY,raw,timestamp,txid,record).encode(),request.headers.get("x-frugal-mac","").encode()):
            raise HTTPException(401,"Invalid MAC")
        if len(record["events"])!=1:
            raise HTTPException(409,"Challenge already consumed")
        try:
            amount = json.loads(raw)["amount"]
            if type(amount) is not int or not 0<amount<=1_000_000:
                raise ValueError()
        except (ValueError,KeyError,TypeError,RecursionError):
            raise HTTPException(422,"Expected positive integer amount up to one million")
        record["events"].append(event(record["events"][0]["digest"],"settled",amount))
        return record["events"][-1]


@app.get("/transactions/{txid}")
def inspect_transaction(txid:str):
    with lock:
        if txid not in records:
            raise HTTPException(404,"Unknown transaction")
        return {"events":list(records[txid]["events"])}
