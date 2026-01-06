# oppdrift authnz lab
Simple python application to demo and test out authentication/authorization using the ORY plattform.

## Get started
You can create a virtual environment and install the dependencies using pip, but I recommend using `uv` to run the project.

Install `uv` (see [docs](https://docs.astral.sh/uv/getting-started/installation/#installation-methods) for more installation methods)

```bash
brew install uv
```

## Run the demo app
```bash
# Create a local .env file with the client secret for the application
echo "CLIENT_SECRET=your_client_secret_here" > .env

# Run the app
uv run main.py
```
You can now visit http://localhost:5000/ in your browser and 

## Exercise
Try to login using the /login route.