from functions.write_file import write_file

test_cases = [
    ('lorem.txt', "wait, this isn't lorem ipsum"),
    ('pkg/morelorem.txt', "lorem ipsum dolor sit amet"),
    ('/tmp/temp.text', "this should not be allowed")
]

for case in test_cases:
    result = write_file("calculator", case[0], case[1])
    
    print(f"Testing {case[0]} with content '{case[1]}'...\n{result}")