# django-react-taxi

## Backend tests

Use Python 3.12 in a virtual environment. From `server/taxi/` run:

```sh
python -m pip install -r requirements-test.txt
python -m pytest --ds=taxi.test_settings trips/tests -q
```

This uses SQLite, temporary uploads and an in-memory channel layer. The test settings and test dependency list are not production configuration. The React client is a separate app in `client/`.

The replacement migration handles clean databases and installations with both branches fully applied. If migration history is partially applied, inspect the existing photo column and migration records before proceeding. Never fake migrations automatically.
