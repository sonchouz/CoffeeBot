from aiohttp import web

# Хранилище акций в памяти
PROMOTIONS = []


async def receive_promotions(request: web.Request) -> web.Response:
    """1С шлёт сюда список активных акций (POST)."""
    global PROMOTIONS
    try:
        data = await request.json()
        if isinstance(data, list):
            PROMOTIONS = data
        else:
            PROMOTIONS = [data]
        print(f"[server] Получено акций от 1С: {len(PROMOTIONS)}")
        return web.Response(text="OK", status=200)
    except Exception as e:
        print(f"[server] Ошибка приёма: {e}")
        return web.Response(text=f"Error: {e}", status=400)


async def get_promotions(request: web.Request) -> web.Response:
    """Бот забирает актуальный список (GET)."""
    return web.json_response(PROMOTIONS)


def create_app() -> web.Application:
    app = web.Application()
    app.router.add_post("/promotions", receive_promotions)
    app.router.add_get("/promotions", get_promotions)
    return app


async def start_server():
    """Запуск сервера в фоне (вызывается из main.py)."""
    app = create_app()
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "127.0.0.1", 8080)
    await site.start()
    print("[server] Локальный сервер запущен на http://127.0.0.1:8080")