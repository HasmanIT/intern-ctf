# 04 · Knock Knock

There's a door behind a small web API. It opens only for visitors who **read the documentation**.

## Your task

1. Install and start the server (it runs only on your own machine):

   ```bash
   python -m pip install -r requirements.txt
   python check.py                          # confirms your setup
   python -m uvicorn app:app --port 8000
   ```

2. Open <http://127.0.0.1:8000/docs>. This is the API's interactive documentation.
3. Call `GET /riddle`. You get a riddle and a **token**.
4. Call `POST /unlock` with the token in the **right header** and the riddle's answer in the **right JSON body**. The docs page tells you both.

The server answers with your `FLAG{...}`. Paste it into the test platform.

You can use the docs page's **Try it out** button, `curl`, Python or any HTTP client.

**Rules:** don't edit `app.py`. Reading it is fair game, but the docs page is quicker.
