import json, subprocess, sys
from HM_response import MsgResponse


def test_formato_storico_invariato():
    r = MsgResponse("ok", {"k": "v"}, response="fatto")
    assert r.dict() == {"status": "ok", "data": {"k": "v"}, "response": "fatto"}
    assert json.loads(r.json()) == r.dict()


def test_media_base64():
    r = MsgResponse("ok", {}, img_base64="AAA")
    assert r.dict()["img_base64"] == "AAA"


def test_extra_aggiuntivo_non_sovrascrive():
    r = MsgResponse("ok", {}, response="x", extra={"results": [{"service": "c1", "ok": True}], "status": "HACK"})
    d = r.dict()
    assert d["results"] == [{"service": "c1", "ok": True}] and d["status"] == "ok"


def test_from_json_conserva_extra():
    r = MsgResponse.from_json(MsgResponse("ok", {}, extra={"results": [1]}).json())
    assert r.extra == {"results": [1]}


def test_flask_response_ancora_funzionante():
    from flask import Flask
    with Flask(__name__).app_context():
        resp = MsgResponse("ok", {"a": 1}, status_code=201, extra={"results": []}).flask_response()
        assert resp.status_code == 201 and resp.get_json()["results"] == []


def test_fastapi_response():
    resp = MsgResponse("ko", {}, response="boom", status_code=502).fastapi_response()
    assert resp.status_code == 502 and json.loads(resp.body)["status"] == "ko"


def test_import_senza_flask():
    code = "import sys; sys.modules['flask']=None; from HM_response import MsgResponse; print(MsgResponse('ok',{}).json())"
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
