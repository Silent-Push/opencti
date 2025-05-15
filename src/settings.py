import os

import yaml
from pycti import get_config_variable

config_file_path = os.path.dirname(os.path.abspath(__file__)) + "/config.yml"
config = (
    yaml.load(open(config_file_path), Loader=yaml.SafeLoader)
    if os.path.isfile(config_file_path)
    else {}
)
API_URI = get_config_variable(
    "API_URI",
    ["silentpush", "api_uri"],
    config,
    False,
    "https://app.silentpush.com/api/v1/merge-api/",
)
API_VERIFY_CERT = get_config_variable(
    "API_VERIFY_CERT",
    ["silentpush", "api_verify_cert"],
    config,
    False,
    False,
)
SILENTPUSH_SIGNATURE = "Silent Push"
ip_diversity_uri = (
    API_URI
    + "explore/padns/lookup/ipdiversity/a/{domain}/?format=json&timeline=1&window=1"
)
enrich_uri = API_URI + "explore/enrich/{type}/{ioc}/?format=json&scan_data=1&explain=1"
API_KEY = get_config_variable("API_KEY", ["silentpush", "api_key"], config)
