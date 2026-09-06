import unittest
from json_rescue_cli.__main__ import rescue

class Tests(unittest.TestCase):
    def test_repairs_common_errors(self):
        value,changes=rescue("```json\n{name: 'Ada', active: True,}\n```")
        self.assertEqual(value,{"name":"Ada","active":True}); self.assertGreaterEqual(len(changes),2)
    def test_valid_untouched(self):
        value,changes=rescue('{"ok": true}'); self.assertEqual(value["ok"],True); self.assertEqual(changes,[])

if __name__ == "__main__": unittest.main()
