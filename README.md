# oppdrift authnz lab
Simple python application to demo and test out authentication/authorization using the ORY plattform.

## Get started
You can create a virtual environment and install the dependencies using pip, but I recommend using `uv` to run the project.

Install `uv` (see [docs](https://docs.astral.sh/uv/getting-started/installation/#installation-methods) for more installation methods)

```bash
brew install uv
```

## Run the demo app
Create a local .env file with the client secret for the application
```bash
echo "CLIENT_SECRET=your_client_secret_here" > .env
```

Update the ORY_ISSUER and CLIENT_ID in `.env.shared`, then run the app with:
```bash
uv run main.py
```
You can now visit http://localhost:5000/ in your browser and 

### Exercise 1
Read through the code in `main.py` and get a grip of how the authentication flow works.

Try to login using the /login route. What's the problem?

<details>
<summary>Hint 1</summary>
Look in the network tab when you try to login. Look for an error message in the redirect response.
</details>

<details>
<summary>Hint 2</summary>
The login provider requires you to use a state parameter. What is is for, and how can you implement it?
https://auth0.com/docs/secure/attack-protection/state-parameters

Can you store the state parameter in the session, and verify it when you get redirected back to your app?
</details>

### Exercise 2
After getting to the consent screen, you should be redirected back to your app. But you get an error when the app tries to retrieve the token?

What is the problem?

<details>
<summary>Hint 1</summary>
The `jwt.decode()` function requires an access_token in order to verify the at_hash claim. Find out how to get the access token and pass it to the function.

More info about at_hash: https://openid.net/specs/openid-connect-core-1_0.html
</details>

### Exercise 3
Experiment with the kind of scopes you can request. What happens if you request `offline` scope?

### Exercise 4
How can you refresh the access token when it expires?

## Documentation links
https://www.ory.com/docs/oauth2-oidc/overview/oauth2-concepts
https://www.ory.com/docs/oauth2-oidc/authorization-code-flow