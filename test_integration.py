import unittest
from unittest.mock import patch
import seatunnel_jev as plugin

class TransformTest(unittest.TestCase):
    def test_row_contract(self):
        context = {'config': {'text_field': 'review', 'question': 'Recommend?'}}
        with patch.object(plugin, 'JevClient') as cls:
            cls.return_value.decide.return_value = {'route': 'yes', 'probability': 0.92, 'state_sha256': 'abc'}
            plugin.open(context)
            self.assertEqual('yes', plugin.process({'review': 'Great ending'}, context)['jev_route'])
            cls.return_value.decide.assert_called_once_with('Great ending')
