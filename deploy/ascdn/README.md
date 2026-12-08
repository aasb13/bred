# Веб-сборка на своём сервере

Публикация браузерной версии «МАШИНЫ» без CDN: статика лежит рядом с приложением, домен и
TLS — на том же хосте.

| Что | Где |
| --- | --- |
| Статика сборки | `/home/desu/srv/ascdn` (`ASCDN_ROOT`), 102 МБ |
| Приложение | `/home/desu/srv/ascdn-app/main.py`, venv `.venv`, uvicorn на `127.0.0.1:8123` |
| Юнит | `/etc/systemd/system/ascdn.service` (`systemctl restart ascdn`) |
| Прокси и TLS | `cauterp`, блок `ascdn.mooo.com` в `/etc/cauterp/config.yaml` |
| Сертификат | `/etc/letsencrypt/live/ascdn.mooo.com/`, продление через certbot |

Сборка кладётся целиком, с заменой:

```bash
~/renpy-sdk/renpy.sh ~/renpy-sdk/launcher web_build /home/desu/bred --destination /tmp/webbuild
rsync -az --delete /tmp/webbuild/ desu@213.138.68.130:/home/desu/srv/ascdn/
```

Всё сразу — контент, веб, архивы, `updates.json` и само приложение — одним заходом:

```bash
python3 art/tools/deploy.py --version 1.16 --content 11 --build-web
```

`--no-server` оставляет `main.py` и юнит в покое; перезапуск требует sudo без пароля для
`systemctl restart ascdn`, иначе шаг падает с понятной ошибкой.

`main.py` сам отдаёт правильные MIME для `index.html`, `renpy.wasm`, `.webp`, `.ogg` и `game.zip`,
поддерживает Range (`206`) и кеширует `/game/**` навсегда — поэтому повторные запуски игры
грузят только изменённые ассеты.

## Порядок выпуска сертификата

Порт 80 у `cauterp` — зашитый 301 на HTTPS, HTTP-01 через него не проходит никогда. Поэтому
сертификат берётся `standalone` на время остановки прокси:

```bash
sudo systemctl stop cauterp
sudo certbot certonly --standalone -d ascdn.mooo.com
sudo systemctl start cauterp
```

Дальше в блоке домена в `/etc/cauterp/config.yaml` прописаны пути
`/etc/letsencrypt/live/ascdn.mooo.com/{fullchain,privkey}.pem`, ключ отдан группе `cauterp`
(`640`). Продление автоматическое: хук `renewal-hooks/pre/stop-cauterp.sh` освобождает порт 80,
`renewal-hooks/post/start-cauterp.sh` поднимает прокси обратно, а
`renewal-hooks/deploy/cauterp-fix-perms.sh` возвращает права на ключ и делает SIGHUP. После
любой правки конфига — `sudo systemctl reload cauterp`; YAML проверять до перезагрузки, иначе
лягут все домены на хосте.
