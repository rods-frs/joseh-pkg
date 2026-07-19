from core import backends
intented = backends.detect_pm()
result = intented.check("kde")
print(result)