#Example-1
from transformers import pipeline

pipe = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5C-Instruct",
    device_map="auto"
)

messages = [
    {
        "role": "user",
        "content": "Explain Python functions with examples."
    }
]

output = pipe(
    messages,
    max_new_tokens=2000,
    do_sample=True,
    temperature=0.9
)

print(output[0]["generated_text"][-1]["content"])
