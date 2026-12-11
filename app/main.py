from fastapi import FastAPI 

app = FastAPI()






# Rodar o projeto
# python -m uvicorn main:app --reload

def somar(a: int, b: int) -> int:
    return a + b


print(somar(10, 20))
print(somar("10", "20"))
print(somar(10, "20"))