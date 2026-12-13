"""SeaTunnel Python transform: add bounded semantic decision fields."""
from jev_common import JevClient

_client = None
_field = None
_config_key = None

def open(context):
    global _client, _field, _config_key
    config = context['config']
    field, question = config['text_field'], config['question']
    threshold = float(config.get('threshold', 0.8))
    judge = JevClient(question, threshold=threshold)
    _client, _field, _config_key = judge, field, (field, question, threshold)

def process(row, context):
    global _client
    config = context['config']
    key = (config['text_field'], config['question'], float(config.get('threshold', 0.8)))
    if _client is None or _config_key != key:
        open(context)
    result = _client.decide(row.get(_field))
    return {'jev_route': result['route'], 'jev_probability': result['probability'],
            'jev_state_sha256': result['state_sha256']}
