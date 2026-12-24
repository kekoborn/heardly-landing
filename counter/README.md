# heardly-visits

Счётчик заходов и нажатий «Скачать» на heardly.pro. Хранит только количество за день, без IP, cookie и идентификаторов.
Отдельный Worker и своя база: лимиты и выкладка `heardly-api` (лицензии, оплата) от него не зависят.

```bash
npx wrangler d1 create heardly-visits                                   # один раз, id вписать в wrangler.toml
npx wrangler d1 execute heardly-visits --remote --file=schema.sql       # один раз
npx wrangler deploy                                                     # без прокси, только с разрешения владельца
npx wrangler d1 execute heardly-visits --remote --json --command "SELECT day,event,source,device,SUM(n) n FROM hits GROUP BY 1,2,3,4"
```

Новую площадку добавлять в двух местах: `SOURCES` в `worker.js` и `HOSTS` в `assets/visits.js`.
