import os
import base64
import hashlib
import secrets
import requests
from dotenv import dotenv_values
from flask import Flask, redirect, request, session, render_template_string
from jose import jwt

config = {
    **dotenv_values(".env"),
    **dotenv_values(".env.shared"),
    **os.environ,
}

app = Flask(__name__)
# This a dummy app, in production use a secure random key
app.secret_key = config["CLIENT_SECRET"]


# ---- helpers ----
def generate_pkce():
    verifier = secrets.token_urlsafe(32)
    challenge = base64.urlsafe_b64encode(
        hashlib.sha256(verifier.encode()).digest()
    ).rstrip(b"=").decode()
    return verifier, challenge

def generate_state():
    return secrets.token_urlsafe(16)

def get_jwks():
    return requests.get(config["JWKS_URL"]).json()

# ---- routes ----
@app.route("/")
def index():
    user = session.get("user")
    if not user:
        return render_template_string("""
        <h2>Welcome Guest</h2>
        <pre>Please <a href="/login">login</a> to see your profile information.</pre>
        """)
    return render_template_string("""
        <h2>Welcome {{ user["email"] }}</h2>
        <pre>{{ user | tojson(2) }}</pre>
        <a href="/logout">Logout</a>
    """, user=user)

@app.route("/login")
def login():
    verifier, challenge = generate_pkce()

    session["pkce_verifier"] = verifier

    return redirect(
        f"{config["AUTH_URL"]}"
        f"?response_type=code"
        f"&client_id={config["CLIENT_ID"]}"
        f"&redirect_uri={config["REDIRECT_URI"]}"
        f"&scope=openid email profile"
        f"&code_challenge={challenge}"
        f"&code_challenge_method=S256"
    )

@app.route("/callback")
def callback():
    code = request.args.get("code")
    verifier = session.pop("pkce_verifier", None)

    token_res = requests.post(
        config["TOKEN_URL"],
        auth=(config["CLIENT_ID"], config["CLIENT_SECRET"]),
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        data={
            "grant_type": "authorization_code",
            "client_id": config["CLIENT_ID"],
            "code": code,
            "redirect_uri": config["REDIRECT_URI"],
            "code_verifier": verifier,
        },
    ).json()

    id_token = token_res["id_token"]

    claims = jwt.decode(
        id_token,
        get_jwks(),
        audience=config["CLIENT_ID"],
        issuer=config["ORY_ISSUER"],
        algorithms=["RS256"],
    )

    session["user"] = claims
    return redirect("/")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)