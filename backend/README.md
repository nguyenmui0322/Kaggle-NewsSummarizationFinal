# Backend FastAPI - YouTube Transcript API

## Cài đặt

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Chạy server

```bash
uvicorn main:app --reload
```

## API

### POST /get-transcript

- Body (JSON):
  ```json
  { "url": "https://www.youtube.com/watch?v=xxxxxxx" }
  ```
- Response:
  ```json
  { "transcript": "...text..." }
  ```

Nếu video không có transcript sẽ trả về lỗi 404.
