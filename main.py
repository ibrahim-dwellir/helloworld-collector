import httpx

URL = "https://postman-echo.com/post"

def main():
    payload = {"message": "Hello, World!"}
    response = httpx.post(URL, json=payload)
    print("Response Status Code:", response.status_code)
    print("Response Body:", response.json())


if __name__ == "__main__":
    main()