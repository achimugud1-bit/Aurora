# Aurora

David Achimugu’s Flask portfolio presents engineering case studies, project source links and a downloadable CV.

![Aurora home page showing the portfolio introduction and selected work](docs/screenshot.webp)

## Run locally

```sh
cd aurora-portfolio
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app run
```

Open http://127.0.0.1:5000. Run `python -m unittest discover -s tests -v` to check case studies, navigation, CV delivery and the local contact flow. See the [application README](aurora-portfolio/README.md) for configuration and hosting.
