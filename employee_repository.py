import requests


class EmployeeRepository:
    def __init__(self, base_url):
        self.base_url = base_url

    def get_employees(self):
        """
        Fetches employees from the API and returns them sorted by ID
        """
        response = requests.get(f"{self.base_url}/employees")

        if response.status_code != 200:
            raise Exception(f"API request failed with status code: {response.status_code}")

        employees = response.json()

        sorted_employees = sorted(employees, key=lambda x: x['id'])
        return sorted_employees