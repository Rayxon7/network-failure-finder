import unittest
from finder import load_network, lost_devices, path_to_internet


class TestFinder(unittest.TestCase):
    def setUp(self):
        self.net = load_network("network.txt")

    def test_switch_failure(self):
        self.assertEqual(lost_devices(self.net, "switch_a"), ["server_db", "server_web"])

    def test_main_router_failure(self):
        lost = lost_devices(self.net, "router_main")
        self.assertIn("laptop_1", lost)
        self.assertNotIn("camera", lost)  # camera uses the backup router

    def test_leaf_failure(self):
        self.assertEqual(lost_devices(self.net, "printer"), [])

    def test_path(self):
        self.assertEqual(path_to_internet(self.net, "laptop_2"),
                         ["laptop_2", "switch_b", "router_main", "internet"])


if __name__ == "__main__":
    unittest.main()
