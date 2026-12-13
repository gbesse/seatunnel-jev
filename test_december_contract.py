import unittest
from unittest.mock import patch
import seatunnel_jev as plugin
class Contract(unittest.TestCase):
    def test_sequential_configuration_switch_refreshes_client_and_field(self):
        first={'config':{'text_field':'a','question':'first'}}
        second={'config':{'text_field':'b','question':'second','threshold':0.9}}
        with patch.object(plugin,'JevClient') as client:
            client.return_value.decide.return_value={'route':'review','probability':None,'state_sha256':'test'}
            plugin.open(first)
            plugin.process({'a':'one'},first)
            plugin.process({'b':'two'},second)
            self.assertEqual(client.call_count,2)
            client.assert_called_with('second',threshold=0.9)
            client.return_value.decide.assert_called_with('two')
