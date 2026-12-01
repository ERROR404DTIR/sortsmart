import unittest
from main import search_materials, validate_catalog

class SortSmartTests(unittest.TestCase):
    def setUp(self):
        self.data={"materials":[{"name":"Glass jar","aliases":["jam jar"],"category":"Local glass","notes":"Rinse"}]}
    def test_search_alias(self):
        self.assertEqual(search_materials(self.data,"jam")[0]["name"],"Glass jar")
    def test_empty_query_rejected(self):
        with self.assertRaises(ValueError): search_materials(self.data," ")
    def test_duplicate_names_rejected(self):
        self.data["materials"].append({"name":"glass JAR","category":"Other"})
        with self.assertRaises(ValueError): validate_catalog(self.data)

if __name__=="__main__": unittest.main()
