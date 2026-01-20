"""
Test script for University Applications API
Includes examples for all API endpoints with various test cases
"""

import requests
import json
from pathlib import Path

# Base URL
BASE_URL = "http://localhost:8000/api"

# Colors for terminal output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'


def print_section(title):
    """Print a section header"""
    print(f"\n{BLUE}{'=' * 60}")
    print(f"{title}")
    print(f"{'=' * 60}{RESET}\n")


def print_response(response, title="Response"):
    """Pretty print API response"""
    print(f"{YELLOW}{title}:{RESET}")
    try:
        print(json.dumps(response.json(), indent=2))
    except:
        print(response.text)
    print(f"Status Code: {response.status_code}\n")


def test_get_universities():
    """Test: GET /api/universities/"""
    print_section("TEST 1: Get All Universities")
    
    try:
        response = requests.get(f"{BASE_URL}/universities/")
        print_response(response, "✓ GET /api/universities/")
        return response.status_code == 200
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}\n")
        return False


def test_get_university_fields(university_id=1):
    """Test: GET /api/universities/<id>/fields/"""
    print_section(f"TEST 2: Get Application Fields for University {university_id}")
    
    try:
        response = requests.get(f"{BASE_URL}/universities/{university_id}/fields/")
        print_response(response, f"✓ GET /api/universities/{university_id}/fields/")
        return response.status_code == 200 and response.json()
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}\n")
        return False


def test_invalid_university():
    """Test: GET /api/universities/<invalid_id>/fields/"""
    print_section("TEST 3: Get Fields for Invalid University (Error Handling)")
    
    try:
        response = requests.get(f"{BASE_URL}/universities/999/fields/")
        print_response(response, "✓ GET /api/universities/999/fields/")
        return response.status_code == 404
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}\n")
        return False


def test_submit_valid_application():
    """Test: POST /api/applications/submit/ (Valid submission)"""
    print_section("TEST 4: Submit Valid Application")
    
    try:
        # Create a test PDF-like file
        test_file_path = Path("test_resume.txt")
        test_file_path.write_text("This is a test resume file")
        
        with open(test_file_path, 'rb') as resume_file:
            data = {
                'university_id': '1',
                'full_name': 'Jane Smith',
                'email': 'jane.smith@example.com',
                'dob': '1998-03-22',
                'gpa': '3.95',
                'degree_program': 'Graduate',
                'statement': 'I am passionate about research and innovation.',
            }
            files = {
                'resume': ('resume.pdf', resume_file, 'application/pdf')
            }
            
            response = requests.post(
                f"{BASE_URL}/applications/submit/",
                data=data,
                files=files
            )
            
        print_response(response, "✓ POST /api/applications/submit/")
        
        # Clean up test file
        test_file_path.unlink()
        
        return response.status_code == 201
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}\n")
        return False


def test_submit_missing_required_field():
    """Test: POST /api/applications/submit/ (Missing required field)"""
    print_section("TEST 5: Submit Application with Missing Required Field")
    
    try:
        data = {
            'university_id': '1',
            'full_name': 'John Incomplete',
            # Missing 'email' field which is required
            'dob': '1996-05-10',
            'gpa': '3.7',
            'degree_program': 'Undergraduate',
        }
        
        response = requests.post(
            f"{BASE_URL}/applications/submit/",
            data=data
        )
        
        print_response(response, "✓ POST /api/applications/submit/ (Missing field)")
        return response.status_code == 400
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}\n")
        return False


def test_submit_invalid_email():
    """Test: POST /api/applications/submit/ (Invalid email format)"""
    print_section("TEST 6: Submit Application with Invalid Email Format")
    
    try:
        data = {
            'university_id': '1',
            'full_name': 'Bad Email',
            'email': 'not-an-email',  # Invalid email
            'dob': '1997-07-15',
            'gpa': '3.5',
            'degree_program': 'Undergraduate',
        }
        
        response = requests.post(
            f"{BASE_URL}/applications/submit/",
            data=data
        )
        
        print_response(response, "✓ POST /api/applications/submit/ (Invalid email)")
        return response.status_code == 400
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}\n")
        return False


def test_submit_invalid_number():
    """Test: POST /api/applications/submit/ (Invalid number format)"""
    print_section("TEST 7: Submit Application with Invalid Number Format")
    
    try:
        data = {
            'university_id': '1',
            'full_name': 'Bad Number',
            'email': 'badnum@example.com',
            'dob': '1998-08-20',
            'gpa': 'not-a-number',  # Invalid number
            'degree_program': 'Undergraduate',
        }
        
        response = requests.post(
            f"{BASE_URL}/applications/submit/",
            data=data
        )
        
        print_response(response, "✓ POST /api/applications/submit/ (Invalid number)")
        return response.status_code == 400
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}\n")
        return False


def test_submit_invalid_date():
    """Test: POST /api/applications/submit/ (Invalid date format)"""
    print_section("TEST 8: Submit Application with Invalid Date Format")
    
    try:
        data = {
            'university_id': '1',
            'full_name': 'Bad Date',
            'email': 'baddate@example.com',
            'dob': '22-06-1999',  # Invalid date format
            'gpa': '3.6',
            'degree_program': 'Undergraduate',
        }
        
        response = requests.post(
            f"{BASE_URL}/applications/submit/",
            data=data
        )
        
        print_response(response, "✓ POST /api/applications/submit/ (Invalid date)")
        return response.status_code == 400
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}\n")
        return False


def test_submit_invalid_select():
    """Test: POST /api/applications/submit/ (Invalid select option)"""
    print_section("TEST 9: Submit Application with Invalid Select Option")
    
    try:
        data = {
            'university_id': '1',
            'full_name': 'Bad Select',
            'email': 'badselect@example.com',
            'dob': '1999-09-25',
            'gpa': '3.4',
            'degree_program': 'InvalidOption',  # Not in options
        }
        
        response = requests.post(
            f"{BASE_URL}/applications/submit/",
            data=data
        )
        
        print_response(response, "✓ POST /api/applications/submit/ (Invalid select)")
        return response.status_code == 400
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}\n")
        return False


def test_get_submission(submission_id=1):
    """Test: GET /api/applications/<id>/"""
    print_section(f"TEST 10: Get Application Submission Details")
    
    try:
        response = requests.get(f"{BASE_URL}/applications/{submission_id}/")
        print_response(response, f"✓ GET /api/applications/{submission_id}/")
        return response.status_code == 200
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}\n")
        return False


def test_invalid_submission():
    """Test: GET /api/applications/<invalid_id>/"""
    print_section("TEST 11: Get Invalid Submission (Error Handling)")
    
    try:
        response = requests.get(f"{BASE_URL}/applications/999/")
        print_response(response, "✓ GET /api/applications/999/")
        return response.status_code == 404
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}\n")
        return False


def test_mit_application():
    """Test: Submit application to MIT with different fields"""
    print_section("TEST 12: Submit Application to MIT")
    
    try:
        test_file_path = Path("test_project.txt")
        test_file_path.write_text("This is a test project file")
        
        with open(test_file_path, 'rb') as project_file:
            data = {
                'university_id': '2',  # MIT
                'first_name': 'Alice',
                'last_name': 'Johnson',
                'contact_email': 'alice.johnson@example.com',
                'portfolio_url': 'https://github.com/alicejohnson',
            }
            files = {
                'project_file': ('project.py', project_file, 'text/plain')
            }
            
            response = requests.post(
                f"{BASE_URL}/applications/submit/",
                data=data,
                files=files
            )
            
        print_response(response, "✓ POST /api/applications/submit/ (MIT Application)")
        
        # Clean up test file
        test_file_path.unlink()
        
        return response.status_code == 201
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}\n")
        return False


def run_all_tests():
    """Run all tests and print summary"""
    print_section("UNIVERSITY APPLICATIONS API - TEST SUITE")
    print("This test suite validates all API endpoints\n")
    
    tests = [
        ("Get Universities", test_get_universities),
        ("Get University Fields", test_get_university_fields),
        ("Invalid University Error", test_invalid_university),
        ("Valid Application Submission", test_submit_valid_application),
        ("Missing Required Field", test_submit_missing_required_field),
        ("Invalid Email Format", test_submit_invalid_email),
        ("Invalid Number Format", test_submit_invalid_number),
        ("Invalid Date Format", test_submit_invalid_date),
        ("Invalid Select Option", test_submit_invalid_select),
        ("Get Submission Details", test_get_submission),
        ("Invalid Submission Error", test_invalid_submission),
        ("MIT Application", test_mit_application),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"{RED}Unexpected error in {test_name}: {e}{RESET}\n")
            results.append((test_name, False))
    
    # Print summary
    print_section("TEST SUMMARY")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = f"{GREEN}✓ PASSED{RESET}" if result else f"{RED}✗ FAILED{RESET}"
        print(f"{test_name}: {status}")
    
    print(f"\n{YELLOW}Total: {passed}/{total} tests passed{RESET}\n")
    
    if passed == total:
        print(f"{GREEN}All tests passed! 🎉{RESET}\n")
    else:
        print(f"{RED}{total - passed} test(s) failed{RESET}\n")


if __name__ == "__main__":
    run_all_tests()
