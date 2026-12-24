print('Hello from repository!')
def print_author():
    from dotenv import load_dotenv
    import os
    load_dotenv(dotenv_path='/home/alinux/prac/virtual_evironment/my.env')
    author = os.getenv('AUTHOR')
    print(f"Автор проекта: {author}")
print_author()
