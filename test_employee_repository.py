import unittest
from unittest.mock import patch, Mock
from employee_repository import EmployeeRepository


class TestEmployeeRepository(unittest.TestCase):

    def setUp(self):
        """Set up test fixtures before each test method."""
        print("\n=== Setting up test fixtures ===")
        self.repo = EmployeeRepository("https://api.example.com")
        self.sample_employees = [
            {"id": 3, "name": "Alice", "position": "Developer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"}
        ]
        print("Sample employees data:", self.sample_employees)

    @patch('employee_repository.requests.get')
    def test_get_employees_success(self, mock_get):
        """Test successful employee retrieval with status code 200"""
        print("\n--- Testing Successful Employee Retrieval ---")

        # Mock the response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = self.sample_employees
        mock_get.return_value = mock_response

        # Call the method
        employees = self.repo.get_employees()

        print("Mocked API call to:", "https://api.example.com/employees")
        print("Original data (unsorted):", self.sample_employees)
        print("Returned data (sorted):", employees)
        print("Number of employees:", len(employees))

        # Assertions
        mock_get.assert_called_once_with("https://api.example.com/employees")
        self.assertEqual(len(employees), 3)
        self.assertEqual(employees[0]['name'], 'Bob')  # First after sorting
        self.assertEqual(employees[1]['name'], 'Charlie')  # Second after sorting
        self.assertEqual(employees[2]['name'], 'Alice')  # Third after sorting

        print("✅ Test passed: Employees retrieved and sorted successfully!")

    @patch('employee_repository.requests.get')
    def test_get_employees_sorted_by_id(self, mock_get):
        """Test that employees are sorted by ID in ascending order"""
        print("\n--- Testing Sorting by ID ---")

        # Mock the response with unsorted data
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = self.sample_employees
        mock_get.return_value = mock_response

        # Call the method
        employees = self.repo.get_employees()

        print("Original data order by ID:", [emp['id'] for emp in self.sample_employees])
        print("Sorted data order by ID:", [emp['id'] for emp in employees])
        print("Expected order: [1, 2, 3]")
        print("Actual order:", [emp['id'] for emp in employees])
        print("Employee names in order:", [emp['name'] for emp in employees])

        # Verify sorting
        expected_order = [1, 2, 3]  # Expected IDs in order
        actual_order = [emp['id'] for emp in employees]

        self.assertEqual(actual_order, expected_order)
        self.assertEqual(employees[0]['id'], 1)
        self.assertEqual(employees[0]['name'], 'Bob')
        self.assertEqual(employees[1]['id'], 2)
        self.assertEqual(employees[1]['name'], 'Charlie')
        self.assertEqual(employees[2]['id'], 3)
        self.assertEqual(employees[2]['name'], 'Alice')

        print("✅ Test passed: Employees correctly sorted by ID!")

    @patch('employee_repository.requests.get')
    def test_get_employees_error_handling(self, mock_get):
        """Test error handling for non-200 status code"""
        print("\n--- Testing Error Handling ---")

        # Mock a failed response
        mock_response = Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        print("Mocking API response with status code: 404")

        # Verify that an exception is raised
        with self.assertRaises(Exception) as context:
            self.repo.get_employees()

        error_message = str(context.exception)
        print("Exception message:", error_message)

        self.assertIn("API request failed with status code: 404", error_message)
        mock_get.assert_called_once_with("https://api.example.com/employees")

        print("✅ Test passed: Error handling works correctly!")


if __name__ == '__main__':
    print("🚀 Starting Employee Repository Tests...")
    unittest.main(verbosity=2)