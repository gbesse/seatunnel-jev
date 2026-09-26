"""SeaTunnel Python transform: add bounded semantic decision fields."""
from jev_common import JevClient

_client = None
_field = None

def open(context):
    global _client, _field
    config = context['config']
    _field = config['text_field']
    _client = JevClient(config['question'], threshold=float(config.get('threshold', 0.8)))

def process(row, context):
    global _client
    if _client is None:
        open(context)
    result = _client.decide(row.get(_field))
    return {'jev_route': result['route'], 'jev_probability': result['probability'],
            'jev_state_sha256': result['state_sha256']}
