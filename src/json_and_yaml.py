import datetime
import io
import json

import yaml
from ruamel.yaml import YAML


# --- JSON from string ---
loaded_json = json.loads('{"user": "Alex", "id": 12345}')
buf = io.StringIO()
json.dump(loaded_json, buf, indent=4)
buf.seek(0)
roundtrip = json.load(buf)


# --- compact / pretty ---
data: dict = {"a": 1, "b": [2, 3]}
compact = json.dumps(data, separators=(",", ":"))
pretty = json.dumps(data, indent=4)


# --- datetime in JSON ---
class CustomJSONEncoder(json.JSONEncoder):
    def default(self, obj: object) -> object:
        if isinstance(obj, (datetime.datetime, datetime.date, datetime.time)):
            return obj.isoformat()
        return super().default(obj)



complex_data = {"ts": datetime.datetime.now(datetime.timezone.utc)}
json_string = json.dumps(complex_data, cls=CustomJSONEncoder, indent=4)


# --- read/write file (uncomment paths) ---
# with Path("my.json").open(encoding="utf-8") as f:
#     loaded_json = json.load(f)
# with Path("my.json").open("w", encoding="utf-8") as f:
#     json.dump(data, f, indent=4, allow_nan=True)


# --- PyYAML ---
yaml_buf = io.StringIO(
    """
defaults:
  adapter: postgres
development:
  database: dev_db
"""
)
loaded_yaml = yaml.safe_load(yaml_buf.getvalue())
out_yaml = io.StringIO()
yaml.dump(loaded_yaml, out_yaml, default_flow_style=False, indent=4, sort_keys=False)


# --- multi-document YAML ---
multi = "---\nuser: alice\n---\nuser: bob\n"
docs = list(yaml.safe_load_all(multi))


# --- ruamel.yaml (preserve comments) ---
yaml_r = YAML()
ruamel_buf = io.StringIO(
    """# header
user:
  name: x
"""
)
ruamel_data = yaml_r.load(ruamel_buf)
out_r = io.StringIO()
yaml_r.dump(ruamel_data, out_r)
