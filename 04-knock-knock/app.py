"""Knock Knock: a tiny API that only opens for visitors who read the docs.

Run:  python -m uvicorn app:app --port 8000
Docs: http://127.0.0.1:8000/docs
"""

import hashlib
import hmac

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="Knock Knock",
    description=(
        "Get a riddle and a token from `GET /riddle`, then unlock the door with `POST /unlock`. "
        "Every detail you need (header name, body shape) is documented on this page."
    ),
    version="1.0.0",
)

_SEED = b"knock-knock/intern-ctf/v1"
_TOKEN = "kk-" + hashlib.sha256(_SEED + b"/token").hexdigest()[:20]
_ANSWER_DIGEST = "a568ef5b2237180b2adcf1d520ac23b3fa6e3d398b8144275962e2aa2e93108c"


def _answer_ok(who: str) -> bool:
    digest = hashlib.sha256(b"knock-knock/answer/" + who.strip().lower().encode()).hexdigest()
    return hmac.compare_digest(digest, _ANSWER_DIGEST)


def _flag_for(token: str) -> str:
    return "FLAG{" + hashlib.sha256(b"knock-knock/flag/" + token.encode()).hexdigest()[:12] + "}"


class Riddle(BaseModel):
    riddle: str
    token: str = Field(description="Send this back in the `X-Knock-Token` header of `POST /unlock`.")


class UnlockRequest(BaseModel):
    who: str = Field(description="The missing word from the riddle, e.g. `{\"who\": \"...\"}`.", max_length=50)


class UnlockResponse(BaseModel):
    message: str
    flag: str


@app.get("/riddle", response_model=Riddle, summary="Get today's riddle and a door token")
def get_riddle() -> Riddle:
    return Riddle(
        riddle="Knock knock. Who's there? ______. ______ who? ______ in, it's cold out here! (a leafy vegetable)",
        token=_TOKEN,
    )


@app.post(
    "/unlock",
    response_model=UnlockResponse,
    summary="Open the door",
    responses={401: {"description": "Missing or wrong token"}, 403: {"description": "Wrong answer"}},
)
def unlock(
    body: UnlockRequest,
    x_knock_token: str | None = Header(default=None, description="The token from `GET /riddle`."),
) -> UnlockResponse:
    if not x_knock_token or not hmac.compare_digest(x_knock_token, _TOKEN):
        raise HTTPException(status_code=401, detail="Who's knocking? Send the token in the right header.")
    if not _answer_ok(body.who):
        raise HTTPException(status_code=403, detail="That's not who's there. Read the riddle again.")
    return UnlockResponse(message="Come on in!", flag=_flag_for(x_knock_token))
