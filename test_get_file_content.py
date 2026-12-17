from functions.get_file_content import get_file_content

if __name__ == "__main__":
    lorem = get_file_content("calculator", "lorem.txt")
    print(f"lorem.txt length: {len(lorem)}")
    print(f"lorem.txt truncated: {'truncated' in lorem}")