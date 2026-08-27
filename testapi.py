from openai import OpenAI




def call_ai_api(prompt):
    MY_API_KEY = "aa-qSfwyd4ZKwS4DebDFXmTkA4UeZXcQBCC5xortKBy2JiGjXkQ" 

    client = OpenAI(
        api_key=MY_API_KEY,
        base_url="https://api.avalai.ir/v1",  # آدرس پایه سرویس AvalAI
    )

    try:
        print("در حال ارسال درخواست به مدل...")
        completion = client.chat.completions.create(
        model="gpt-5.5",  # یا هر مدلی که در پنل شما فعال است
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
        )

        # چاپ پاسخ دریافت شده
        return completion.choices[0].message.content

    except Exception as e:
        return f"خطایی رخ داد: {e}"

prompt = "پایتخت ایران کجاست"
generated_code = call_ai_api(prompt)
print(generated_code)

