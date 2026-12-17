# bridgehead-landingpage
A simple landingpage for the [bridgehead](https://github.com/samply/bridgehead).

## Getting Started

```bash
docker run -dp 8000:80 -e HOST=<Your Hostname> -e SITE_NAME="<Name of your site>" -e PROJECT=<project> -e ENVIRONMENT=<production/test> samply/bridgehead-landingpage
```

The page is then available at http://localhost:8000.

| Variable      | Description                                                                 |
|---------------|-----------------------------------------------------------------------------|
| `HOST`        | Hostname of the bridgehead, used to build links to local services          |
| `SITE_NAME`   | Name of your site, shown in the header                                      |
| `PROJECT`     | One of the modules in [`projects/`](projects), e.g. `ccp`, `bbmri`, `minimal` |
| `ENVIRONMENT` | `production`, or anything else (e.g. `test`) to mark the page as a test system |

The container serves a health check at `/health`.

## Adding a Project

1. Create `projects/<project>.py` with `projectname_friendly`, `services` and, optionally, a `contact` (see [`projects/ccp.py`](projects/ccp.py)).
2. Add the logo as `static/<project>.svg`. Without it, the footer is rendered without a logo.

## Development

```bash
pip install -r requirements-dev.txt
pytest
```

To run the page locally:

```bash
PROJECT=ccp SITE_NAME=Teststandort HOST=localhost ENVIRONMENT=test flask run
```
