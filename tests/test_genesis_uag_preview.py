import unittest
from unittest.mock import patch

import genesis_uag_preview as gateway


class GatewayPreviewTests(unittest.TestCase):
    @patch("genesis_uag_preview.service_status")
    def test_status_allowlists_fields(self, status):
        status.return_value = {
            "version": "0.7.0",
            "private_field": "must-not-be-returned",
            "capabilities": ["internal-only"],
        }
        result = gateway.genesis_status()
        self.assertEqual(result["version"], "0.7.0")
        self.assertNotIn("private_field", result)
        self.assertNotIn("capabilities", result)
        self.assertFalse(result["provider_execution"])
        self.assertEqual(result["mode"], "read_only_local")

    def test_discovery_exposes_only_two_read_only_tools(self):
        result = gateway.discover_capabilities()
        self.assertEqual(
            {tool["name"] for tool in result["tools"]},
            {"genesis_status", "discover_capabilities"},
        )
        self.assertTrue(all(tool["read_only"] for tool in result["tools"]))
        self.assertFalse(result["tenant_access"])
        self.assertFalse(result["provider_execution"])
        self.assertFalse(result["warden_admission_granted"])


if __name__ == "__main__":
    unittest.main()
