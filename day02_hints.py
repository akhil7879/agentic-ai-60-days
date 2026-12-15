# # def add(a: int, b: int) -> int:
# #     return a + b

# # print(add(2, 3))
# # print(add("2", "3"))

# from pydantic import BaseModel, Field, ValidationError

# class Task(BaseModel):
#     title: str
#     priority: int = Field(default=3, ge=1, le=5)
#     done: bool = False
#     tags: list[str] = []

# # 1. Sahi data
# t = Task(title="Notes likho")
# print(t)

# # 2. String "4" bheja, int milega?
# t2 = Task(title="Quiz do", priority="4")
# print(t2)
# print(type(t2.priority))

# # 3. Galat data
# try:
#     Task(title="Day 2 padho", priority="bahut zyada")
# except ValidationError as e:
#     print(e)

# # 4. Range se bahar
# try:
#     Task(title="Revision", priority=9)
# except ValidationError as e:
#     print(e)
    
# import json

# t = Task(title="Notes likho", tags=["day2"])

# print(t.model_dump())        # Python dict
# print(t.model_dump_json())   # JSON string

# data = '{"title": "Pydantic seekho", "priority": 2}'
# t3 = Task.model_validate_json(data)   # JSON string se object
# print(t3)

# print(json.dumps(Task.model_json_schema(), indent=2))  # Schema    


import json
from datetime import date
from pydantic import BaseModel, Field, ValidationError


class Task(BaseModel):
    title: str = Field(min_length=3)
    priority: int = Field(default=3, ge=1, le=5)
    due_date: date
    done: bool = False
    tags: list[str] = []


# 1. Sahi Task
t = Task(title="Pydantic practice", priority=4, due_date="2026-12-20", tags=["day2"])
print("Sahi task:", t.model_dump_json())

# 2. Teen galat Task
galat_data = [
    {"title": "Hi", "due_date": "2026-12-20"},                     # title chhota
    {"title": "Revision", "priority": 9, "due_date": "2026-12-20"}, # priority 5 se zyada
    {"title": "Quiz do", "due_date": "kal"},                        # date galat
]

for data in galat_data:
    try:
        Task(**data)
    except ValidationError as e:
        print("\nError:", e.errors()[0]["msg"])

# 3. JSON string se Task
data = '{"title": "Pydantic seekho", "priority": 2, "due_date": "2026-12-15"}'
t2 = Task.model_validate_json(data)
print("\nJSON se bana:", t2)
print("due_date ka type:", type(t2.due_date))

# 4. Schema
print("\nSchema:")
print(json.dumps(Task.model_json_schema(), indent=2))