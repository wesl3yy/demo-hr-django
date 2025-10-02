from django.test import TestCase, Client
from unittest.mock import patch

# Create your tests here.
class DepartmentSearchViewTests(TestCase):
    def setUp(self):
        self.client = Client()

    @patch("department.services.DepartmentService.search_departments")
    def test_department_search_basic(self, mock_search):
        mock_departments = [
            type("Department", (), {
                "id": "2467980b-633e-4a4b-aeaf-b6e8025390ab",
                "name": "dada",
                "description": "2467980b-633e-4a4b-aeaf-b6e8025390ab",
                "organization_id": "2467980b-633e-4a4b-aeaf-b6e8025390ab"
            })(),
        ]
        mock_search.return_value = mock_departments

        response = self.client.get("/department/search/", {"keyword": "HR", "page": 1, "page_size": 2})
        self.assertEqual(response.status_code, 200)

        json_data = response.json()
        self.assertIn("total", json_data)
        self.assertIn("page", json_data)
        self.assertIn("page_size", json_data)
        self.assertIn("results", json_data)

        # Pagination works: only 2 results per page
        self.assertEqual(json_data["page_size"], 2)
        self.assertEqual(json_data["page"], 1)
        self.assertEqual(len(json_data["results"]), 1)
