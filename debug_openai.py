import openai, inspect
import sys

print("IMPORT OPENAI FROM:", openai.__file__)
print("Client class from:", inspect.getsourcefile(openai.OpenAI))
print("sys.path:", sys.path)
