from functions.get_file_content import get_file_content

if __name__ == "__main__":
    test_files = ['lorem.txt', 'main.py', 'pkg/calculator.py', '/bin/cat', 'pkg/does_not_exist.py']
    for test_file in test_files:
        content = get_file_content("calculator", test_file)
        print(f"Reading from: {test_file}...")
        print(f"{test_file} length: {len(content)}")
        print(f"{test_file} truncated: {'truncated' in content}")
        print(content)